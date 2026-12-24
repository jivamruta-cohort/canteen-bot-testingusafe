"""Mission 1's official test. It runs on your pull request."""

from bot import greet


def test_the_bot_has_its_own_greeting():
    assert "from the starter" not in greet()
