# XNoob

> Promoting AI intelligence, and human stupidity :)

XNoob is an idea for a writing keyboard. You write like you always write, and it fixes the text for you: spelling, grammar, things that don't make sense, facts that look wrong. The fixed text still sounds like you, not like a robot. One keyboard, works in every app, and your writing stays private.

**This repo is a technical plan.** There is no real app and no trained model here. The code in `sketch/` is small and simple, only to show how some parts could work. The `rewrite` step is a stub where a language model would go.

## Why

Most correction tools fix the grammar and make everyone sound the same. Most AI writing tools send everything you type to a server. XNoob tries to do the opposite on both points:

1. keep the way you write
2. keep the text on your phone as much as possible

## What it does

- finds spelling and grammar mistakes
- finds logic problems: sentences that contradict each other, ideas that jump
- flags facts that look wrong or have no support, and does not change them silently
- learns your style from your own writing, on the device
- rewrites the whole text in that style, in one pass
- changes the tone for who you are writing to (boss, friend, professor)

## Repo

```
docs/
  vision.md          what it is and what it is not
  architecture.md    the pipeline and where each part runs
  style-model.md     how it learns your writing style
  checks.md          the kinds of mistakes and how to find them
  privacy.md         what leaves the device, what doesn't
  evaluation.md      how we would know it works
  roadmap.md         releases and sprints
  open-questions.md  things not decided yet
  original-plan.md   the first plan, in Arabic and English
sketch/              small python examples
tests/               tests for the examples
```

## Try the sketches

Python 3.9 or newer. No packages needed except pytest for the tests.

```
python -m pytest
```

```python
from sketch.pipeline import run
from sketch.style_profile import build_profile

mine = build_profile(open("my_old_messages.txt").read())
fixed, issues = run("I will send it to ali@example.com. I will will not send it.", mine, tone="formal")
print(fixed)
for i in issues:
    print(i.kind, i.message)
```

## Status

Plan only. Written by Hadir Montaser Ali. Closed source, not open for contributions.
