import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sketch.anonymize import anonymize, restore
from sketch.checks import run_checks
from sketch.pipeline import run
from sketch.style_profile import build_profile, distance, style_card


def test_anonymize_and_restore():
    text = "Mail ali@example.com or call 0100 123 4567, ask Sara. Mail ali@example.com again."
    clean, mapping = anonymize(text, names=["Sara"])
    assert "ali@example.com" not in clean
    assert "Sara" not in clean
    assert "4567" not in clean
    # same email twice -> same placeholder
    assert clean.count("<EMAIL_1>") == 2
    assert restore(clean, mapping) == text


def test_repeated_word():
    kinds = [i.kind for i in run_checks("I will will send it.")]
    assert "repeat" in kinds


def test_number_mismatch():
    issues = run_checks("It takes 3 days to ship. Then 4 days to clear.")
    assert any(i.kind == "inconsistency" for i in issues)


def test_number_same_is_fine():
    assert not run_checks("It takes 3 days. Really, 3 days.")


def test_contradiction():
    issues = run_checks("The room is empty. The room is not empty.")
    assert any(i.kind == "logic" for i in issues)


def test_clean_text_has_no_issues():
    assert run_checks("This is a normal text. It has nothing wrong.") == []


def test_profile_and_distance():
    short = build_profile("Hey! Ok. Sure thing! Don't worry. See you!")
    long_ = build_profile(
        "I would like to inform you that the meeting, which was planned for Monday, "
        "has been moved to the following week, and the new details will be sent later.")
    assert short["avg_sentence_len"] < long_["avg_sentence_len"]
    assert distance(short, short) == 0
    assert distance(short, long_) > 0
    assert "short sentences" in style_card(short)


def test_pipeline_keeps_private_details():
    profile = build_profile("Hi. I write short messages. Ok?")
    fixed, issues = run("Send it to ali@example.com. I will will do it.", profile, tone="formal")
    assert "ali@example.com" in fixed
    assert "will will" not in fixed
    assert issues


def test_pipeline_rejects_big_changes():
    profile = build_profile("Hi there.")
    text = "A short text."
    fixed, _ = run(text, profile, rewrite=lambda *a: "completely different words here")
    assert fixed == text
