from codex import greet


def test_greet_default() -> None:
    assert greet() == "Hello, world!"
