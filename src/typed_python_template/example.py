"""Small typed example code for the template."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class User:
    name: str


def greet(user: User) -> str:
    return f"Hello, {user.name}"
