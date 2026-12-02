# Test cases:
# 1. User 1: Notifications are True -> expect True.
# 2. User 2: Settings are missing -> expect False.
# 3. User 3: Settings exist but notifications are missing -> expect False.
# 4. Additional case: Notifications are False -> expect False.

import pytest
from profile_validator import is_notified


@pytest.mark.parametrize("user, expected", [
    ({"settings": {"notifications": True}}, True),
    ({"settings": {"notifications": False}}, False),
    ({"settings": {}}, False),
    ({}, False),
])
def test_is_notified(user, expected):
    assert is_notified(user) == expected