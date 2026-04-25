"""Tests for hello.py"""

from hello import hello, goodbye


def test_hello():
    result = hello("World")
    assert result == "Hello World", f"Expected 'Hello World', got '{result}'"


def test_goodbye():
    result = goodbye("World")
    assert result == "Goodbye World", f"Expected 'Goodbye World', got '{result}'"


def test_hello_name():
    result = hello("Alice")
    assert result == "Hello Alice", f"Expected 'Hello Alice', got '{result}'"