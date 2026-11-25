import re
from collections import Counter

# very small version of the style profile from docs/style-model.md
# a real one would also keep word frequencies, an embedding, per-recipient counts...

SENTENCE_END = r"[.!?؟]+"
CONTRACTIONS = re.compile(r"\b\w+'(t|s|re|ve|ll|d|m)\b", re.I)


def split_sentences(text):
    return [s.strip() for s in re.split(SENTENCE_END, text) if s.strip()]


def build_profile(text):
    sentences = split_sentences(text)
    words = re.findall(r"\w+", text.lower())
    if not sentences or not words:
        return None

    n_words = len(words)
    return {
        "avg_sentence_len": n_words / len(sentences),
        "avg_word_len": sum(len(w) for w in words) / n_words,
        "commas_per_sentence": text.count(",") / len(sentences),
        "exclaim_rate": text.count("!") / len(sentences),
        "question_rate": (text.count("?") + text.count("؟")) / len(sentences),
        "contraction_rate": len(CONTRACTIONS.findall(text)) / n_words,
        "smiley_rate": len(re.findall(r"[:;]-?[)D(]", text)) / len(sentences),
        "starters": Counter(split_first_words(sentences)).most_common(5),
        "n_words": n_words,
    }


def split_first_words(sentences):
    return [s.split()[0].lower() for s in sentences if s.split()]


def distance(a, b):
    """how far two profiles are. 0 = same. only compares the numeric parts."""
    keys = [k for k in a if isinstance(a[k], float) and k in b]
    total = 0.0
    for k in keys:
        scale = max(abs(a[k]), abs(b[k]), 1e-6)
        total += abs(a[k] - b[k]) / scale
    return total / len(keys)


def style_card(profile):
    """short description of the style, goes into the model instructions"""
    if profile is None:
        return "no style known yet, keep the text close to the original"
    lines = []
    if profile["avg_sentence_len"] < 8:
        lines.append("short sentences")
    elif profile["avg_sentence_len"] > 18:
        lines.append("long sentences")
    if profile["contraction_rate"] > 0.02:
        lines.append("uses contractions")
    else:
        lines.append("rarely uses contractions")
    if profile["exclaim_rate"] > 0.3:
        lines.append("often uses exclamation marks")
    if profile["smiley_rate"] > 0.1:
        lines.append("uses smileys")
    if profile["starters"]:
        lines.append("often starts with: " + ", ".join(w for w, _ in profile["starters"][:3]))
    return "; ".join(lines)
