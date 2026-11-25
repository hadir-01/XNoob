# Evaluation

How we would know if XNoob works. None of this has been run yet. It is the test plan.

## 1. Mistake finding

Take clean texts and add mistakes on purpose, so we know the right answer.

| test | how |
|---|---|
| spelling and grammar | change random words, remove letters, break agreement |
| repeats and inconsistency | duplicate words, change a name or number in the middle of a text |
| logic | insert a sentence that contradicts an earlier one |

Measure: precision (of what the tool flagged, how much was a real mistake) and recall (of the real mistakes, how many were flagged). Precision matters more at the start, because false alarms make people leave.

## 2. Did it change too much?

Compare the output to the input with edit distance.

- `edit_ratio = changed characters / total characters`
- a text with 2 mistakes should not have 40% changed
- set a budget per mode: "fix only" (very small), "improve" (medium), "rewrite" (large)
- if the output is above the budget, throw it away and use the quick fixes

## 3. Does it sound like the person?

Two ways, one cheap and one honest.

**Cheap: style distance.** Build the profile of the person from older texts. Build the profile of the rewritten text. Compare the two (the sketch uses the difference between a few numbers, a real version would use word frequencies and an embedding). Smaller is better. Also compare to a plain, non-personal rewrite. The personal rewrite must be closer than that one, or the style part adds nothing.

**Honest: ask people.** Give the writer three versions of a text: their original, the plain AI rewrite, the XNoob rewrite. Ask "which one would you send?" and "which one sounds like you?". With friends and classmates at first. A real result needs more than a few people.

## 4. Does it keep the meaning?

The rewrite must not change facts. Check numbers, names and dates before and after. If any of them changed and the user did not accept it, mark the output as failed.

## 5. Privacy tests

- send a set of fake private texts through the cleaning step and count what is still there (emails, phones, names). The goal is zero for the easy kinds, and a known, low number for the hard kinds
- look at the network traffic of the app. Only the allowed fields should appear
- check that a password field is never read

## 6. Speed

| step | target |
|---|---|
| quick checks | feels instant |
| full check on a short message | a couple of seconds |
| offline small model | slower is accepted, but it must not freeze the keyboard |

These targets are guesses. They need real measurements on real phones.
