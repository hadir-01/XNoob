import re

from .anonymize import anonymize, restore
from .checks import run_checks
from .style_profile import style_card

# the whole flow from docs/architecture.md, with a fake model in the middle

TONES = ("friendly", "neutral", "formal", "simple")


def fake_rewrite(clean_text, issues, card, tone):
    """stand-in for the language model.

    the real call would send clean_text, the issues, the style card and the tone,
    and get back the fixed text as JSON. here we only remove repeated words
    so the rest of the pipeline can be tested.
    """
    return re.sub(r"\b(\w+)(\s+\1\b)+", r"\1", clean_text, flags=re.I)


def edit_ratio(before, after):
    """rough size of the change. real version would use edit distance"""
    if not before:
        return 0.0
    same = sum(1 for a, b in zip(before, after) if a == b)
    return 1 - same / max(len(before), len(after))


def run(text, profile, tone="neutral", rewrite=fake_rewrite, names=(), max_change=0.4):
    if tone not in TONES:
        raise ValueError(f"tone must be one of {TONES}")

    clean, mapping = anonymize(text, names)
    issues = run_checks(clean)
    card = style_card(profile)

    answer = rewrite(clean, issues, card, tone)

    # if the model changed too much, do not trust it
    if edit_ratio(clean, answer) > max_change:
        answer = clean

    return restore(answer, mapping), issues
