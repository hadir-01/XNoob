# Privacy

A keyboard sees everything you type. People are right to be careful with that, so this part of the plan has to be strict.

## Rules

1. The keyboard never reads password, payment, or one-time-code fields.
2. The user chooses which apps XNoob works in. The default is off, not on.
3. Keystrokes are not logged. XNoob only reads the text when the user asks for a check.
4. No account, no email, no phone number. Nothing to link a request to a person.
5. The style profile stays on the device.
6. Anything sent to a server is cleaned first, and the server keeps nothing.

## What leaves the device

Only when a server model is used, and only this:

| sent | not sent |
|---|---|
| the cleaned text (names, emails, phone numbers, long numbers, links replaced by placeholders) | the original text |
| the style card (a short description, no real sentences unless the user allows) | the profile and the saved sentences |
| the tone and the language | app name, device id, account id |
| a random one-time request id | any id that stays the same between requests |

## Cleaning: anonymize and restore

Before sending, the device replaces private details:

```
"Send the file to ali@example.com before 5 May, call 0100 123 4567"
        becomes
"Send the file to <EMAIL_1> before <DATE_1>, call <PHONE_1>"
```

The mapping `<EMAIL_1> -> ali@example.com` stays on the device. When the answer comes back, the device puts the real values back. The server never sees them.

What it catches: emails, phone numbers, links, long numbers, dates, and names from a local list (the user's contacts, if the user allows it, or names learned from the text). What it can miss: a private detail written in a way no rule expects, like a nickname or a street name. So this is a reduction of risk, not a guarantee, and the docs and the app should say so.

## Randomization

The plan says "anonymization and randomization". Here is what each could mean in practice. These are ideas to test, not finished designs.

- **One-time ids.** Every request gets a new random id and a new random key. The server can't tell that two requests came from the same person.
- **No timing pattern.** Requests can be sent with a small random delay, and short texts can be padded to a few fixed sizes, so the size of the text says less.
- **Noise on statistics.** If we ever want to learn something from many users (for example, which type of issue is rejected most), the device adds noise before sending a number, like "randomized response". The server only learns the total, not what one person did. This is optional and off by default.
- **Order shuffling.** If texts from many users are ever used for improving models, they are mixed and cut up so a sequence from one person can't be rebuilt. Only with opt in.

## Sync between devices

The style profile can be moved to another device of the same person.

- the file is encrypted on the device before upload
- the key never goes to the server. It is carried by a pairing code (shown on the first device, typed on the second)
- the server stores a blob it can't read, with no name on it
- if the user loses all devices, the profile is lost. That is on purpose, it is the price of not holding a key for them

## Threats and what we do

| threat | plan |
|---|---|
| server is hacked | it only has cleaned text and no profile. Nothing is stored after the request |
| someone steals the phone | profile file is encrypted with a key in the system keystore, and the app can ask for the screen lock |
| a malicious app reads the keyboard data | no history file, nothing kept after the check |
| the user thinks a keyboard is a keylogger | open explanation in the app, show exactly what was sent for the last request, a "send nothing" mode that only uses the device |
| the app is used to profile someone | no ids, no account. Style profile can't be exported in readable form without the user |

## Limits

- Cleaning with rules will miss some private details.
- A model on a server still reads the cleaned text for a moment. For text that must never leave the phone, the user should use offline mode.
- Style itself can say who you are. We can't remove it from the text and also keep the style.
- This is a plan. Nothing here has been built or tested, and it hasn't been reviewed by a security expert.
