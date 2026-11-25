# Learning your style

The goal: after the tool has seen some of your writing, the rewrite should look like you wrote it on a good day.

## Two parts

**1. A style profile** is numbers and examples, made from your own texts. It lives on the device.

**2. A style card** is a short description made from the profile, plus a few of your real sentences. It goes into the model's instructions when we rewrite. The model is not retrained. This is much cheaper, much more private, and it works from the first day.

## What goes into the profile

| feature | example |
|---|---|
| sentence length | short and punchy, or long with commas |
| punctuation habits | many "!" or none, "..." , the Arabic question mark |
| contractions | "don't" vs "do not" |
| formality | greetings, "dear", "hey" |
| favorite words and phrases | repeated expressions, how you start and end messages |
| emoji and emoticons | ":)" every time, or never |
| mixed languages | Arabic with English words, how often you switch |
| typical mistakes | the same wrong spelling again and again (that is a signal for the spell checker, not for the style) |

All of these are counted per recipient type too (messages to friends vs to teachers), so the tone control has a real baseline.

## How the profile learns

- it starts empty. The user can paste some old texts or just use the keyboard
- every sent text (only if the user allows it for that app) updates the counts
- recent texts weigh more than old ones, because people change
- accepted edits count as "this is me". Rejected edits count as "this is not me"
- nothing is learned from texts the keyboard didn't see, and nothing from password fields

## Making the rewrite closer to you

1. Build the style card from the profile.
2. Pick 3 to 5 real sentences of the user that are close in topic or length to the new text. This is a small search over your own saved sentences (embedding on the device).
3. Give the model the text, the issues, the style card, the example sentences and the tone.
4. Check the answer: compare the profile of the answer with the user's profile. If it is far away, ask again with a stronger hint, or fall back to small fixes.

## Tone by recipient

Tone is a shift from the baseline, not a new voice.

```
final style = your baseline + shift(tone)
formal    -> fewer contractions, no slang, full greetings
friendly  -> keep it close to the baseline
simple    -> shorter sentences, easier words
```

How does the tool know who you write to? It doesn't read contacts or the "To:" field. The user picks a tone with one tap, or sets a default tone per app (work chat = formal, family chat = friendly). This is less magic but it keeps the privacy promise.

## Controls for the user

- **stay close** slider: from "only fix mistakes" to "rewrite everything"
- **reset style**: delete the profile
- **see my style**: show the profile in plain words ("you use short sentences, you often start with 'so'")

## Risks

- **Copying a bad habit.** If you always make the same mistake, the style model may copy it. So mistakes are kept apart from style (last row of the table).
- **Too little data.** With few texts the profile is noisy. Until there is enough, the tool uses lighter rewriting.
- **Style drift.** A style card that is too strong can make writing sound like a caricature. The "stay close" slider and the distance check help here.
- **Style is personal data.** It can identify someone. That is why it never leaves the device in plain form.
