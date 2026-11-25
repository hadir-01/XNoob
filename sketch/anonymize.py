import re

# step 2 and step 6 of the pipeline (docs/architecture.md)
# replace private details with placeholders, keep the map on the device,
# put the real values back after the model answers

PATTERNS = [
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")),
    ("URL", re.compile(r"https?://\S+")),
    ("PHONE", re.compile(r"\+?\d[\d\s-]{7,}\d")),
    ("NUMBER", re.compile(r"\b\d{5,}\b")),
]


def anonymize(text, names=()):
    """returns (clean_text, mapping). names = known names from a local list"""
    mapping = {}
    counters = {}

    def swap(kind, match):
        value = match.group(0)
        for placeholder, original in mapping.items():
            if original == value:  # same value twice gets the same placeholder
                return placeholder
        counters[kind] = counters.get(kind, 0) + 1
        placeholder = f"<{kind}_{counters[kind]}>"
        mapping[placeholder] = value
        return placeholder

    for kind, pattern in PATTERNS:
        text = pattern.sub(lambda m, k=kind: swap(k, m), text)

    for name in names:
        pattern = re.compile(r"\b" + re.escape(name) + r"\b")
        text = pattern.sub(lambda m: swap("NAME", m), text)

    return text, mapping


def restore(text, mapping):
    for placeholder, original in mapping.items():
        text = text.replace(placeholder, original)
    return text
