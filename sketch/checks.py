import re
from dataclasses import dataclass

from .style_profile import split_sentences

# step 3, the cheap rules (docs/checks.md)
# the model does the hard part later, these only catch the easy things


@dataclass
class Issue:
    kind: str
    span: tuple      # (start, end) in the text
    message: str
    confidence: float


def repeated_words(text):
    issues = []
    for m in re.finditer(r"\b(\w+)\s+\1\b", text, re.I):
        issues.append(Issue("repeat", m.span(), f'"{m.group(1)}" is repeated', 0.9))
    return issues


def inconsistent_numbers(text):
    """same unit with different numbers, like '3 days' and then '4 days'"""
    seen = {}
    issues = []
    for m in re.finditer(r"\b(\d+)\s+(days?|weeks?|months?|years?|people|students|hours?)\b", text, re.I):
        number, unit = m.group(1), m.group(2).lower().rstrip("s")
        if unit in seen and seen[unit][0] != number:
            issues.append(Issue(
                "inconsistency", m.span(),
                f"{number} {unit} here, but {seen[unit][0]} {unit} before. Is this on purpose?", 0.5))
        seen.setdefault(unit, (number, m.span()))
    return issues


NEGATIONS = re.compile(r"\b(not|never|no)\b|n't\b", re.I)


def simple_contradictions(text):
    """two sentences that are the same except one has a negation. very naive"""
    sentences = split_sentences(text)
    issues = []
    for i, a in enumerate(sentences):
        for b in sentences[i + 1:]:
            if normalize(a) == normalize(b) and bool(NEGATIONS.search(a)) != bool(NEGATIONS.search(b)):
                start = text.find(b)
                issues.append(Issue("logic", (start, start + len(b)),
                                    f'this says the opposite of: "{a}"', 0.7))
    return issues


def normalize(sentence):
    s = NEGATIONS.sub("", sentence.lower())
    return re.sub(r"\W+", " ", s).strip()


def run_checks(text):
    issues = []
    for check in (repeated_words, inconsistent_numbers, simple_contradictions):
        issues.extend(check(text))
    return sorted(issues, key=lambda i: i.span[0])
