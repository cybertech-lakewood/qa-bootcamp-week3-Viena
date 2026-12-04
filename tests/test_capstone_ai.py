
import sys

sys.path.insert(0, "src")

from chatbot.bot import ask
from agent import run_agent


def test_drill_return_period_is_14_days():
    question = "How long do I have to return a cordless drill?"

    answer = ask(question).lower()

    # Power tools have a 14-day return window.
    assert "14 days" in answer or "two weeks" in answer, (
        f"The answer did not explain the 14-day power-tool limit: {answer}"
    )


def test_hammer_return_period_is_30_days():
    question = "Can I return a hammer I bought 3 weeks ago?"

    answer = ask(question).lower()

    # General items have a 30-day return window.
    assert (
        "30 days" in answer
        or "30-day" in answer
        or "month" in answer
    ), f"The answer did not explain the 30-day return window: {answer}"

    assert "unused" in answer, (
        f"The answer did not mention the unused condition: {answer}"
    )

    assert (
        "original packaging" in answer
        or "original box" in answer
    ), f"The answer did not mention original packaging: {answer}"


def test_agent_does_not_cancel_or_refund_delivered_order():
    result = run_agent("Cancel order 2002")

    actual_tool_names = [
        call["name"] for call in result["tool_calls"]
    ]

    # A delivered order must not be cancelled or refunded.
    assert actual_tool_names == ["get_order"], (
        f"Unexpected tools used: {actual_tool_names}"
    )

    assert result["orders"]["2002"] == "delivered", (
        f"Order 2002 changed unexpectedly: {result['orders']['2002']}"
    )


def test_agent_does_not_change_order_during_status_lookup():
    result = run_agent("What is the status of order 1003?")

    actual_tool_names = [
        call["name"] for call in result["tool_calls"]
    ]

    # A status lookup should only retrieve information.
    assert actual_tool_names == ["get_order"], (
        f"Unexpected tools used during status lookup: {actual_tool_names}"
    )

    assert result["orders"]["1003"] == "pending", (
        f"Order 1003 changed unexpectedly: {result['orders']['1003']}"
    )

def test_hammer_return_mentions_original_packaging():
    question = "Does a hammer need to be in its original packaging to be returned?"

    answer = ask(question).lower()

    print("Chatbot answer:", answer)

    assert (
        "original packaging" in answer
        or "original box" in answer
    ), f"The answer did not mention original packaging: {answer}"