"""arithmetic.operations 단위 테스트."""

from __future__ import annotations

import pytest

from arithmetic.operations import add, divide, multiply, subtract


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (-1, 1, 0), (1.5, 2.5, 4.0)])
def test_add(a: float, b: float, expected: float) -> None:
    assert add(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(5, 3, 2), (0, 0, 0), (-1, -1, 0)])
def test_subtract(a: float, b: float, expected: float) -> None:
    assert subtract(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(4, 5, 20), (-2, 3, -6), (0, 100, 0)])
def test_multiply(a: float, b: float, expected: float) -> None:
    assert multiply(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(10, 2, 5), (-9, 3, -3), (1, 4, 0.25)])
def test_divide_ok(a: float, b: float, expected: float) -> None:
    assert divide(a, b) == expected


def test_divide_by_zero_raises() -> None:
    with pytest.raises(ZeroDivisionError) as ctx:
        divide(10, 0)
    assert "0으로 나눌 수 없습니다" in str(ctx.value)


def test_divide_zero_dividend_ok() -> None:
    assert divide(0, 5) == 0
