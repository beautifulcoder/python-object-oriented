# Chapter 2 running findings

Ran Chapter 2 examples in the repository `.venv` with Python 3.14.11.

## Validation

- `pytest -q`: 7 tests passed.
- Doctests passed for `point_1.py`, `point_2.py`, `point_3.py`,
  `model.py`, `first_class.py`, `main.py`, and `formatter.py`.
- Running `point_4.py` printed
  `p1.calculate_distance(p2)=5.0`.
- Running `bad_hints.py` raised the intended runtime demonstration:
  `TypeError: not all arguments converted during string formatting`.
- Strict mypy reported 7 errors in 4 files.

## Findings

- `point_4.py`'s `help(Point)` doctest is stale under Python 3.14.11. The
  test expects Python's older rendered help text, including a quoted
  forward-reference signature and "Data descriptors found here". The actual
  help text uses `other: Point` and "Data descriptors". This is 1 doctest
  failure in the module.
- `bad_hints.py` is a deliberate type-checking example: `odd("Hello,
  world!")` passes a string where `odd` requires `int`, and the runtime
  raises `TypeError` instead of producing an odd/even result.
- `model.py` is a case-study scaffold. `Hyperparameter.classify()` is
  intentionally TODO and returns `""`; therefore the tested scaffold reports
  quality `0.0`.
- Strict mypy findings are:
  - 3 untyped/import-marker errors for `ecommerce`, `ecommerce.products`,
    or `ecommerce.database` imports;
  - 1 empty-body error in `Formatter.format()`; and
  - 3 other ecommerce package import errors (7 errors across 4 files).
- Chapter 2's doctest and pytest behavior is otherwise compatible with
  Python 3.14.11.
