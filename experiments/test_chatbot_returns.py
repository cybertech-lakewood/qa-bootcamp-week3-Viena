
import sys

sys.path.insert(0, "src")

from chatbot.bot import ask


def test_hammer_return_mentions_original_packaging():
    question = (
        "Does a hammer need to be in its original packaging "
        "to be returned?"
    )

    answer = ask(question).lower()

    print("Chatbot answer:", answer)

    assert (
        "original packaging" in answer
        or "original box" in answer
    ), f"The answer did not mention original packaging: {answer}"
