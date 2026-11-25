# Open questions

Not decided yet.

1. **Arabic in version 1?** The plan lists "more languages" only in 2.0. But Arabic is the first language of the person who made the plan, and a lot of people who write mixed Arabic and English would use it. Arabic is harder (dialects, diacritics, writing direction). Maybe English first and Arabic right after, maybe both from the start.
2. **Which model?** A big hosted model is easy and good. A small model on the phone is private but weaker. How good is "good enough" for rewriting in someone's style? Needs a test.
3. **Where does the style card come from?** Written by a rule from the numbers, or written by the model from sample texts. The second one sounds better but needs the model to see the user's sentences, which hurts privacy.
4. **How to learn without reading everything?** Learning from every message is strong but feels like surveillance. Learning only from texts the user marks ("learn from this") is slower but easier to trust.
5. **Android accessibility.** The floating bubble needs the accessibility permission, which app stores look at closely. Is the bubble worth the risk of being rejected?
6. **iOS limits.** Keyboards on iOS can't use the network without "full access" and can't read other apps. The offline model might be required there.
7. **Information check without internet.** A model can be wrong about facts and sound sure. Maybe the check should say less ("this might be wrong") and never give a corrected value.
8. **Money.** Free with limits, subscription, or only business API. Not decided.
9. **Name of the check types in the app.** "Logic error" may sound rude to a user. Needs UX work.
10. **Sprint plan.** In the original plan the part for sprint 2 contains the text of release 1.5 and the next sprint is called sprint 3. I read it as a copy mistake and put the 1.0 sprints in order in `roadmap.md`. The two last sprints there are my proposal.
