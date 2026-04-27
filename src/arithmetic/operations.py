"""사칙연산 순수 로직. 입출력 없음."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(dividend: float, divisor: float) -> float:
    """나눗셈. 나누는 수가 0이면 ZeroDivisionError."""
    if divisor == 0:
        raise ZeroDivisionError(
            "0으로 나눌 수 없습니다. 나누는 수(divisor)는 0이 될 수 없습니다."
        )
    return dividend / divisor
