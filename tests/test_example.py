from __future__ import annotations

from typed_python_template import User, greet


def test_greet() -> None:
    assert greet(User(name="Frank")) == "Hello, Frank"
