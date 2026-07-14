OPERATORS = {"+", "-", "*", "/"}


def parse_expression(text: str) -> dict:
    tokens = text.split()
    if len(tokens) != 3:
        raise ValueError(f"expected 'number operator number', got: {text!r}")

    a_raw, op, b_raw = tokens
    if op not in OPERATORS:
        raise ValueError(f"unknown operator: {op!r}")

    try:
        a = float(a_raw)
        b = float(b_raw)
    except ValueError:
        raise ValueError(f"invalid number in expression: {text!r}")

    return {"op": op, "a": a, "b": b}
