# Checks

What the tool looks for, and how. Each check gives an issue: a kind, the place in the text, a message, and a confidence number.

| kind | example | first try |
|---|---|---|
| spelling | "recieve" | dictionary and the user's own word list |
| grammar | "he go to school" | rules for the common cases, model for the rest |
| repeat | "I will will send" | rule |
| inconsistency | "Ali" in line 1, "Ahmed" in line 5. "3 days" then "4 days" | rule: collect names, numbers, dates and units, compare |
| logic | "The room is empty. The two guests sat in the room." | model, with a few rules for easy cases |
| jump in an idea | paragraph about food, next sentence about taxes, no link | model |
| information | "Cairo is the capital of Morocco" | model flags it with a low or high confidence. Never changed silently |
| unsupported claim | "everyone agrees that..." | model flags it, suggests softer wording |

## Logic and information, in more detail

This is the part that makes XNoob different from a normal spell checker, so it needs a clear plan.

**Step A: claims.** Take the text apart into small statements ("the meeting is on Monday", "we have 12 people").

**Step B: compare.** Check the statements against each other. Two statements about the same thing with different values are a conflict. Simple version: compare names, numbers, dates and negations. Better version: ask the model "do these two statements contradict each other?" only for pairs that look related.

**Step C: facts.** For statements about the world (not about the text itself), the model gives:

- a confidence that the statement is correct
- if it is low, a short reason

Version 1 has no internet lookup. So the tool says "this looks wrong, please check" and does not invent a correction. If the user turns on lookup later (opt in), the tool can show a source.

**Step D: the user decides.** Every issue can be accepted, rejected or ignored for this text. Rejecting a type of issue many times lowers how often that type is shown.

## Confidence and noise

Too many false alarms will make people stop using it. So:

- show only issues above a threshold. Start high, and lower it as the models get better
- spelling and repeats are always shown (they are almost always right)
- information issues are shown in a lighter color than logic issues
- group small issues, don't show 15 separate marks in a short message

## Arabic

Arabic has its own problems: the same word with and without diacritics, different spellings of "alef" and "ya", Egyptian dialect in chat, mixing with English. It is not decided yet if Arabic is in version 1 (see `open-questions.md`). The checks are written so the language is a parameter, not hard coded.
