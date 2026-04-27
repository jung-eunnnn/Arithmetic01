"""콘솔 입출력. 연산은 arithmetic.operations에 위임."""

from __future__ import annotations

from arithmetic import add, divide, multiply, subtract


def _print_header() -> None:
    print("=== Arithmetic (사칙연산) ===")
    print("연산: + (덧셈), - (뺄셈), * (곱셈), / (나눗셈), q (종료)")
    print()


def _try_read_float(label: str) -> float | None:
    raw = input(f"{label}: ").strip()
    if not raw:
        print("[오류] 숫자를 입력하세요.")
        return None
    try:
        return float(raw)
    except ValueError:
        print("[오류] 올바른 실수 형식이 아닙니다.")
        return None


def run_session() -> None:
    _print_header()
    ops = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    while True:
        op = input("연산자 (+ - * / 또는 q): ").strip()
        if op.lower() == "q":
            print("종료합니다.")
            break
        if op not in ops:
            print("[오류] +, -, *, / 중 하나 또는 q를 입력하세요.\n")
            continue

        a = _try_read_float("첫 번째 수 (a)")
        if a is None:
            print()
            continue
        b = _try_read_float("두 번째 수 (b)")
        if b is None:
            print()
            continue

        try:
            result = ops[op](a, b)
            print()
            print(f"[결과] a = {a}, b = {b}, 연산 = {op}")
            print(f"[결과] 결과 = {result}")
        except ZeroDivisionError as ex:
            print()
            print(f"[오류] {ex}")

        print()
