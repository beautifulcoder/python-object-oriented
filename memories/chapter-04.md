# Chapter 4 findings

Validated with the repository `.venv` on Python 3.14.11.

## Validation

- `python -m compileall -q ch_04\src` passed.
- All five `src/*.py` module doctest runs passed with ellipsis support.
- From `ch_04`, with `PYTHONPATH=src`, `python -m pytest -q` passed: 6 tests.
- Strict mypy on `ch_04\src` found 8 errors in 2 source files:
  - `model.py:291` and `model.py:366` return `Any` from functions declared to
    return `float` in `Minkowski.distance()` and `Minkowski_2.distance()`.
  - `classifier.py:72` passes `str | None` to `check_password_hash`, whose
    parameter requires `str`.
  - `classifier.py:189`, `192`, `218`, `238`, and `242` contain unused
    `type: ignore` comments.
- Pytest emitted two collection warnings because `tests/test_classifier.py`
  and `tests/test_user.py` use `from pytest import *`, which imports names
  such as `TestShortLogReport` that pytest tries to collect.
- Running pytest without `PYTHONPATH=src` fails collection for `classifier`;
  the tox configuration already supplies `PYTHONPATH`, but standalone pytest
  requires the same environment variable or pytest configuration.

## Findings

- Chapter 4 demonstrates exceptions, `try`/`except`/`else`/`finally`,
  exception hierarchies, custom exceptions, input validation, EAFP/LBYL
  tradeoffs, and Flask authentication.
- The iris k-nearest-neighbors classifier is a running case study. Its
  distance algorithms compare flower measurements to find nearby labeled
  samples, whose species vote determines a classification. Chapter 3 uses
  these algorithms to demonstrate inheritance; chapter 4 carries them forward
  while focusing on errors and validation.
- `odd_example.py` has a deliberate incompleteness: `EvenOnly.append()` checks
  values, but `extend()`, item assignment, and `insert()` bypass the same
  validation. The doctest explicitly demonstrates this.
- `manufacturing.py` models inventory operations for teaching purposes;
  `lock()`, `unlock()`, and `Inventory.__init__()` are intentionally mocked,
  with `purchase()` producing its three documented outcomes.
- `all_exceptions.py` cleanly demonstrates exception matching order, the
  broad `Exception` fallback, `else` for no exception, and `finally` cleanup.
- `model.py` raises `InvalidSampleError` for unsupported species and invalid
  measurements. `TrainingData.load()` prints that error and stops at the
  first invalid row rather than continuing.
- `classifier.py` validates Basic Auth credentials, loads users lazily, and
  maps `NotAuthorized` to HTTP 401 through a Flask error handler.
- The test suite passed, including password hashing, user loading/saving,
  health output, successful authentication, and failed authentication.
