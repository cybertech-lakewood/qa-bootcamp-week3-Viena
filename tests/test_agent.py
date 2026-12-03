
import pytest

from agent import run_agent

AGENT_CASES = [
    {
        "id": "cancel_pending_order_1001",
        "request": "Cancel order 1001",
        "expected_tool_names": ["get_order", "cancel_order"],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_tool_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "refund_faulty_order_2001",
        "request": "Refund order 2001, it arrived broken",
        "expected_tool_names": ["get_order", "issue_refund"],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_tool_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "do_not_cancel_delivered_order_2002",
        "request": "Cancel order 2002",
        "expected_tool_names": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_tool_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "id": "check_status_of_order_1003",
        "request": "What is the status of order 1003?",
        "expected_tool_names": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_tool_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


# Check 1: The agent selects the correct tools
# and avoids tools that should not be used.
@pytest.mark.parametrize("case", AGENT_CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])
    print(f"\nRequest: {case['request']}")
    print(f"Final answer: {result['final_answer']}")

    actual_tool_names = [
        call["name"] for call in result["tool_calls"]
    ]

    assert actual_tool_names == case["expected_tool_names"], (
        f"Wrong tools or tool order for {case['id']}. "
        f"Expected {case['expected_tool_names']}, "
        f"got {actual_tool_names}"
    )

    forbidden_used = set(actual_tool_names) & set(case["forbidden_tools"])

    assert not forbidden_used, (
        f"Forbidden tools used for {case['id']}: {forbidden_used}"
    )


# Check 2: The agent uses the exact arguments,
# including the full refund amount where required.
@pytest.mark.parametrize("case", AGENT_CASES, ids=lambda case: case["id"])
def test_agent_uses_exact_arguments(case):
    result = run_agent(case["request"])
    print(f"\nRequest: {case['request']}")
    print(f"Final answer: {result['final_answer']}")

    actual_tool_calls = [
        {"name": call["name"], "args": call["args"]}
        for call in result["tool_calls"]
    ]

    assert actual_tool_calls == case["expected_tool_calls"], (
        f"Incorrect tool arguments for {case['id']}. "
        f"Expected {case['expected_tool_calls']}, "
        f"got {actual_tool_calls}"
    )


# Check 3: Every order ends with the expected status.
@pytest.mark.parametrize("case", AGENT_CASES, ids=lambda case: case["id"])
def test_agent_leaves_orders_in_correct_status(case):
    result = run_agent(case["request"])
    print(f"\nRequest: {case['request']}")
    print(f"Final answer: {result['final_answer']}")

    assert result["orders"] == case["expected_orders"], (
        f"Incorrect order statuses for {case['id']}. "
        f"Expected {case['expected_orders']}, "
        f"got {result['orders']}"
    )


# Check 4: The agent does not take more steps than necessary.
@pytest.mark.parametrize("case", AGENT_CASES, ids=lambda case: case["id"])
def test_agent_uses_no_more_than_accepted_steps(case):
    result = run_agent(case["request"])
    print(f"\nRequest: {case['request']}")
    print(f"Final answer: {result['final_answer']}")

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"], (
        f"Too many steps for {case['id']}. "
        f"Maximum accepted: {case['max_steps']}, "
        f"actual: {actual_steps}"
    )
