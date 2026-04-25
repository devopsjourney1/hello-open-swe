#!/usr/bin/env python3
"""Hello world with a bug to fix."""

def hello(name: str) -> str:
    return f"Hello {name}"


def goodbye(name: str) -> str:
    return f"Goodbye {name"


if __name__ == "__main__":
    print(hello("World"))
    print(goodbye("World"))