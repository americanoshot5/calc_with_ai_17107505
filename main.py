from calculator import core, parser


def main() -> None:
    text = input("계산할 내용을 입력하세요 (예: 3 + 5): ")
    parsed = parser.parse_expression(text)
    result = core.calculate(parsed["op"], parsed["a"], parsed["b"])
    print(result)


if __name__ == "__main__":
    main()
