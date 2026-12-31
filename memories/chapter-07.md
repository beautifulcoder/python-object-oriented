# Chapter 7 findings

Validated with the repository `.venv` on Python 3.14.11.

## Validation

- `python -m compileall -q ch_07\src ch_07\tests` passed.
- Standalone pytest passed: 1 placeholder test passed.
- Source doctests passed except `src/model_t.py`'s named-tuple example. The
  expected Python 3.14 traceback text has changed: it now says the
  `TrainingKnownSample` object has no attribute `classification` and no
  `__dict__` for setting new attributes.
- Strict mypy found 7 errors in 2 files:
  - `src/classifier.py:82-83`: `check_password_hash` receives
    `str | None` from `User.password`; guard or normalize the optional value.
  - `src/classifier.py:176`, `179`, `204`, `224`, and `228`: the corresponding
    Flask and `g.user` type-ignore comments are unused in strict mypy.
  - `src/queue_example.py:145`: the `[abstract]` ignore on `WalkList`,
    `WalkDeque`, and `WalkThread` construction is unused.

## Findings

- Chapter 7 contrasts four representations for classifier samples:
  mutable dataclasses in `src/model.py`, NamedTuples in `src/model_t.py`,
  frozen dataclasses in `src/model_f.py`, and dataclass stock containers in
  `src/dc_stocks.py`. The mutable model makes identity data hash-unusable,
  while the frozen model keeps `Sample`/`KnownSample` immutable and hashable.
- `src/model.py` demonstrates mutable dataclass inheritance: every sample
  retains mutable fields and `TrainingKnownSample` is unhashable because
  dataclass equality is still active.
- `src/model_t.py` nests a `KnownSample` inside `TrainingKnownSample`,
  `TestingKnownSample`, and `UnknownSample` wrappers. It preserves immutability
  only for the nested tuple types; the wrapper classes remain mutable.
- `src/model_f.py` uses frozen dataclass composition for
  `TrainingKnownSample` and frozen inheritance for `Sample`/`KnownSample`.
  `TestingKnownSample` and `UnknownSample` remain mutable and hold a
  classification value.
- All three model variants define `Hyperparameter.classify` with the same
  k-NN shape: weak-reference the training data, sort `(distance, known)`,
  count the first `k` species, and return `most_common()[0]`.
- `src/lists.py` shows both object methods and key functions: `MultiItem`
  customizes `<` and `==`, `total_ordering` supplies remaining comparisons,
  `by_timestamp` isolates timestamp conversion, and `sort(key=...)` supports
  both named and lambda keys.
- `MultiItem.__eq__` casts every `other` object to `MultiItem` and dereferences
  `datetime` at `src/lists.py:62`; comparing a `MultiItem` with an unrelated
  type raises `AttributeError` instead of returning `False`.
- `letter_frequency` in `src/lists.py:12` and `src/dictionaries.py:10` are
  equivalent examples of list and dict counting approaches. The list version
  scans a fixed `CHARACTERS` list and raises `ValueError` for characters outside
  the ASCII letters plus space set; the dict and `Counter` versions accept any
  character.
- `src/dictionaries.py` demonstrates `setdefault`, `defaultdict` with `int`,
  a custom missing-key factory, and `Counter`; the custom factory in
  `letter_frequency_2` only uses a returned string for missing keys and does
  not insert the missing key.
- `src/queue_example.py` shows list, `deque`, and `queue.Queue` implementations
  behind the same `DirectoryVisitor` interface. List FIFO removal is
  O(n), `Deque` use is O(1) at both ends, and `ThreadQueue` adds thread-safe
  synchronization.
- `DirectoryVisitor.visit` skips hidden directories except when traversing
  descendants: the explicit `__pycache__` check is redundant for ordinary
  package trees because the earlier dot-prefix check already skips it.
- `src/dc_stocks.py` uses plain, defaulted, ordered, and nested default
  dataclass patterns. `Stock` permits unexpected attributes by default;
  `StockOrdered` provides lexicographic ordering over all fields.
- `src/classifier.py` demonstrates Flask app setup, CSV-backed `Users`,
  HTTP Basic authentication, and JSON health/whoami endpoints.
- `User.valid_password` has a real optional-type problem: `bool(self.password)`
  narrows truthiness imperfectly for static analysis, so the password check
  should explicitly require `self.password is not None` before calling
  `check_password_hash`.
- The classifier authentication has no explicit malformed Authorization
  handling. Invalid base64 or decoded credentials without `:` can raise before
  `NotAuthorized` is returned.
- `ch_07/tests/test_model.py` contains only a passing placeholder; Chapter 7
  relies on doctests and has no behavioral pytest coverage for its models,
  data structures, queue walkers, or Flask endpoints.
- `ch_07/pyproject.toml` references `docs/examples.md` and
  `docs/case_study_7.md`, but neither file exists under `ch_07`; that tox
  doctest configuration would fail when run outside the current source-only
  doctest command.
