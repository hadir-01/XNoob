# Architecture

## The pipeline

One request goes through these steps. The user sees one result at the end.

```
keyboard / bubble / extension
        |
        v
 1. capture        text box content + app name (nothing else)
        |
        v
 2. clean          remove names, emails, numbers -> placeholders   [device]
        |
        v
 3. quick checks   cheap rules: repeated words, number mismatch,
        |          simple contradictions, dates                    [device]
        v
 4. analysis       model finds grammar, logic and info problems,
        |          returns a list of issues with confidence        [device or server]
        v
 5. rewrite        model fixes the issues in the user's style,
        |          for the chosen tone                             [device or server]
        v
 6. restore        put the real names and numbers back             [device]
        |
        v
 7. review         show the result with the changes marked,
                   user accepts or rejects each one
        |
        v
 8. feedback       accepted / rejected edits update the style
                   profile                                         [device only]
```

Steps 4 and 5 can be a single model call that returns JSON:

```json
{
  "text": "the corrected text",
  "issues": [
    {"kind": "logic", "span": [41, 77], "message": "contradicts the first sentence",
     "confidence": 0.8, "suggestion": "..."}
  ]
}
```

One call is cheaper and faster than two, and the model can see the whole text when it decides what to fix.

## Where things run

| part | device | server |
|---|---|---|
| capture, clean, restore, review | yes | no |
| quick checks | yes | no |
| style profile and its storage | yes, always | never |
| analysis and rewrite | small model, offline | bigger model, only on cleaned text |
| sync between devices | encrypted before it leaves | stores encrypted blobs it can't read |

The idea is that the server is optional. At the start (release 1.0) the heavy model runs on a server because small models are not good enough yet. Later a small model on the device can do most requests (Q4 in the roadmap).

## Cheap first, model second

Most texts have problems that simple rules can find. So step 3 runs before the model. It does three things:

- finds the easy problems for free and without sending anything anywhere
- gives the model a list of hints, so it checks them instead of searching blindly
- if the text is clean and short, the model is not called at all

## Parts by platform

| platform | how it hooks in | limit |
|---|---|---|
| Android | custom keyboard (IME) | full control of the text box |
| Android | floating bubble with the accessibility service | reads text from other apps, needs a strong permission and a clear explanation to the user |
| iOS | custom keyboard extension | no network unless the user gives "full access", so the offline model matters more here |
| browser | extension for Chrome and Edge | only works in the browser |
| Web | simple page | paste and fix |

A shared core library does steps 2, 3, 6 and 8 so all platforms behave the same. Only capture and review are different per platform.

## Style profile storage

A small file on the device (see `style-model.md`), encrypted with a key kept in the system keystore (Android Keystore, iOS Keychain). Not backed up in plain form. For sync, the encrypted file is moved between devices, and the key is carried by a pairing code the user types.

## Failure cases

- no internet: use the small model, or only the quick checks
- model gives a very different text: reject it. If the edit distance is too big compared to the issues found, fall back to the quick fixes only (see `evaluation.md`)
- text contains a password field or a payment field: do nothing, the keyboard never reads these
