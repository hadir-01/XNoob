# Roadmap

The first plan was in Arabic and English (see `original-plan.md`). This is the same plan in English, a bit tidier. Things I added or filled in are marked **(new)**.

## Four quarters

| quarter | focus | what happens |
|---|---|---|
| Q1 | foundation and research | study the market and other tools, define personas and use cases, first UI/UX, first grammar engine, text pipeline, study user-style learning (embeddings and behavior), plan the architecture |
| Q2 | AI and core features | add the LLM rewriting model, text correction engine, logic error detection, information error module, first Android app and a simple web version, full privacy policy |
| Q3 | more platforms | iOS, browser extension, keyboard integration, floating bubble with the accessibility API, better logic and information accuracy, improve the experience from beta feedback |
| Q4 | advanced and business | small offline model, smart tone control based on the user's style, API for companies and content teams, partners and a way to earn money |

## Releases

### 1.0 Core (8 weeks, 4 sprints)

- grammar and spelling correction
- basic rewriting
- style learning v1: remembers sentences and phrases the user repeats
- logic check v1: contradictions and sudden jumps in an idea
- information check v1: marks unclear or unsupported claims, gives general alternatives, no live search
- privacy: style data stays on the device, randomization, no profile that can be tracked

### 1.5 Multi-platform (6 weeks)

- iOS
- Chrome and Edge extension
- floating bubble (works without changing the keyboard)
- encrypted writing sync between devices
- better information correction (suggest better information)
- better logic correction (checking how the argument flows)

### 2.0 Advanced AI (10 weeks)

- tone control: formal, friendly, professional, simple
- full logic analysis: logical fallacies, how well ideas connect
- better accuracy for information, with a knowledge graph
- full keyboard (IME) integration
- encrypted cloud backup
- more languages
- business API

## Sprints for 1.0

**Sprint 1, weeks 1-2: foundation and architecture**
- requirements document, UI wireframes, system architecture
- git and DevOps setup, text parsing pipeline
- grammar rules, spelling dictionary
- main screens, project structure
- outcome: grammar and spelling baseline

**Sprint 2, weeks 3-4: AI and the first correctors**
- connect the app to the AI backend
- learn writing style from past texts
- contradiction detection model, inaccurate information model
- connect the UI to the results, "Rewrite result" screen
- outcome: rewriting engine, style learning v1, logic v1, information v1, secure local storage

**Sprint 3, weeks 5-6 (new, proposed)**
- anonymize and restore step (see `privacy.md`)
- review screen: changes marked, accept or reject
- feedback loop from accepted and rejected edits into the profile
- first Android keyboard build
- tests with seeded mistakes (see `evaluation.md`)

**Sprint 4, weeks 7-8 (new, proposed)**
- improve false alarms using test results
- beta with a small group, collect feedback
- fix, tune the "stay close" setting, polish
- release 1.0

## What I would build first

If time is short, this order gives something useful early:

1. quick checks and the review screen (works with no AI at all)
2. cleaning and restoring private details
3. style profile and style card
4. model call for analysis and rewrite
5. everything else
