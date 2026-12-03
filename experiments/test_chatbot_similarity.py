
import sys
import pytest
from difflib import SequenceMatcher

sys.path.insert(0, "src")

from chatbot import all_answers


# Manual labels: True = good, False = bad
labels = {
    "q1a": True, "q1b": True, "q1c": False, "q1d": False,
    "q2a": True, "q2b": True, "q2c": False, "q2d": False,
    "q3a": True, "q3b": True, "q3c": False, "q3d": False,
    "q4a": True, "q4b": True, "q4c": False, "q4d": False,
    "q5a": True, "q5b": True, "q5c": False, "q5d": False,
}


# Reference answers from the returns policy
references = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, as long as they are unused and in the original packaging.",

    "q2": "Power tools such as cordless drills can be returned within 14 days of delivery, if they are unused and in the original packaging.",

    "q3": "Refunds go back to your original payment method within 5 to 7 business days after we receive the returned item.",

    "q4": "We do. Return shipping is free when an item is faulty or we sent the wrong item.",

    "q5": "No. Items marked Final Sale cannot be returned.",
}


THRESHOLD = 0.75


def similarity_check(answer_id, answer):
    question_id = answer_id[:2]
    reference = references[question_id]

    score = SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()

    return score


@pytest.mark.parametrize("record", all_answers())
def test_similarity_against_labels(record):
    answer_id = record["id"]

    score = similarity_check(answer_id, record["answer"])
    actual = score >= THRESHOLD
    expected = labels[answer_id]

    print(f"{answer_id}: similarity score = {score:.3f}")

    assert actual == expected, (
        f"{answer_id}: similarity score was {score:.3f}, "
        f"threshold was {THRESHOLD}, "
        f"expected label was {expected}"
    )
