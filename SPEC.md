# Calc with AI — Spec

## 목적
기본 사칙연산을 수행하는 단순 계산기 모듈. CLI로 "3 + 5" 형태의 입력을 받아 결과를 출력한다.

## 범위
- 기본 사칙연산: 덧셈(+), 뺄셈(-), 곱셈(*), 나눗셈(/)
- 나눗셈 0으로 나누기 등 예외 처리
- CLI 입력 파싱 ("숫자 연산자 숫자" 형태, 예: `3 + 5`)
- CLI 진입점 (`main.py`)

범위 밖 (이번 단계에서 다루지 않음): 자연어 질의 처리(AI), 괄호/연산자 우선순위를 포함한 복합 수식 파싱, 삼각함수/로그 등 공학용 계산, GUI.

## 아키텍처

```
Calc_with_ai/
  main.py                 # CLI 진입점
  calculator/
    __init__.py
    core.py                # 사칙연산 엔진 (순수 함수)
    parser.py               # "숫자 연산자 숫자" 문자열 -> (op, a, b) 파싱
  tests/
    test_core.py
    test_parser.py
  requirements.txt
  SPEC.md
```

## 모듈 계약

### `calculator.core`
- `add(a: float, b: float) -> float`
- `subtract(a: float, b: float) -> float`
- `multiply(a: float, b: float) -> float`
- `divide(a: float, b: float) -> float` — `b == 0`이면 `ZeroDivisionError` 발생
- `calculate(op: str, a: float, b: float) -> float` — `op`는 `"+" "-" "*" "/"` 중 하나. 알 수 없는 연산자는 `ValueError`

### `calculator.parser`
- `parse_expression(text: str) -> dict` — `"3 + 5"` 같은 문자열을 `{"op": "+", "a": 3.0, "b": 5.0}` 형태로 변환
- 형식이 맞지 않으면(토큰 개수 불일치, 숫자 변환 실패 등) `ValueError` 발생

### `main.py`
- 표준 입력으로 `"숫자 연산자 숫자"` 문장을 받아 `parser.parse_expression` → `core.calculate` 순으로 처리해 결과 출력

## 서브에이전트 검증 기준
- **SubAgent1 문서 정합성 검증**: 코드가 이 SPEC.md의 모듈 계약(함수 시그니처, 예외 처리 규칙)과 일치하는지 확인
- **SubAgent2 Parser 검증**: `parser.py`의 입력 파싱 로직이 정상 입력/비정상 입력을 모두 올바르게 처리하는지 구현/개선
- **SubAgent3 Test verify**: `tests/` 하위 테스트가 SPEC의 계약을 실제로 커버하는지 검증 (누락 케이스 포함)
- **SubAgent4 Compliance Verify**: 불필요한 의존성, 예외 처리 누락 등 보안/규정 준수 관점에서 검증
