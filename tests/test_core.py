from nemoclaw import greet


def test_greet_default():
    assert greet() == "Hello, world!"


def test_greet_named():
    assert greet("NemoClaw") == "Hello, NemoClaw!"
