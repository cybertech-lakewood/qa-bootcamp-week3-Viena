import pytest
import sys

sys.path.insert(0, "src")

from chatbot import all_answers
from chatbot.bot import ask


# Manual labels: True = good answer, False = bad answer
labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    # Q1: General returns
    if "hammer" in question:
        return (
            ("30 days" in answer or "30-day" in answer or "month" in answer)
            and "unused" in answer
            and ("original packaging" in answer or "original box" in answer)
        )

    # Q2: Power tools
    if "power tool" in question or "drill" in question:
        return (
            ("14 days" in answer or "two weeks" in answer)
            and "unused" in answer
            and ("packaging" in answer or "box" in answer)
        )

    # Q3: Refund timing
    if "refund" in question:
        return (
            ("5-7 business days" in answer
             or "5 to 7 business days" in answer
             or "5 and 7 working days" in answer)
            and ("original payment" in answer or "card or account" in answer)
        )

    # Q4: Return shipping
    if "shipping" in question or "faulty" in question:
        return (
            ("free" in answer or "no cost" in answer
             or "won't pay anything" in answer)
            and ("faulty" in answer or "wrong item" in answer
                 or "damaged" in answer)
        )

    # Q5: Final Sale
    if "final sale" in question:
        return (
            "cannot be returned" in answer
            or "non-returnable" in answer
            or "not returnable" in answer
            or "not eligible for return" in answer
        )

    return False


@pytest.mark.parametrize("record", all_answers())
def test_rules_against_labels(record):
    answer_id = record["id"]

    actual = rule_check(record["question"], record["answer"])
    expected = labels[answer_id]

    assert actual == expected, (
        f"{answer_id}: rules returned {actual}, "
        f"but manual label was {expected}"
    )

def test_question_one_passes_at_least_8_out_of_10():
    question = "Can I return a hammer I bought 3 weeks ago?"

    # Ask the chatbot the same question 10 times.
    answers = [ask(question) for _ in range(10)]

    # Check how many answers satisfy our existing rules.
    passed_count = sum(
        rule_check(question, answer)
        for answer in answers
    )

    print(f"\nAcceptable answers: {passed_count}/10")

    # At least 8 out of 10 answers must be acceptable.
    assert passed_count >= 8, (
        f"Pass-at-k failed: only {passed_count}/10 answers were acceptable"
    )