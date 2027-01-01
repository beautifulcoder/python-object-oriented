# Chapter 9 findings

Validated with the repository `.venv` on Python 3.14.11.

## Validation

- `python -m compileall -q ch_09\src ch_09\tests` passed.
- Standalone pytest passed with `PYTHONPATH=src`: 6 tests passed.
  `tests\test_readers.py` emits a pytest collection warning because it imports
  wildcard names from pytest, including `TestShortLogReport`.
- `tests\data_conversion.py` ran successfully from `ch_09` and converted
  `bezdekiris.data` into the existing JSON, NDJSON, and YAML dataset files.
- Source doctests passed when run from `ch_09`, except
  `src\distances.py`: the Python 3.14 result for the Cambridge leg differs
  slightly in its last displayed decimal places.
- Strict mypy on `ch_09\src` found 10 errors in 2 source files:
  - `model.py`: an unused jsonschema import ignore, missing PyYAML stubs,
    and `Any` returns from `Sorensen.distance` and `Minkowski_2.distance`.
  - `classifier.py`: `str | None` passed to `check_password_hash`, plus five
    unused Flask-related `type: ignore` comments.
- The pyproject `tox` configuration references missing
  `docs\examples.md` and `docs\case_study_9.md`, and declares `readme =
  "README.md"` even though Chapter 9 contains `README.rst`.

## Findings

- The Flask demo exists to show the OOP boundary where domain objects cross
  application serialization formats: `User` owns user state and password
  behavior, `Users` owns collection/loading/saving behavior, `NotAuthorized`
  carries an application exception and HTTP status, and route/decorator code
  adapts HTTP and JSON into those objects. The point is not the Flask
  framework itself: it demonstrates that serialization is a boundary concern,
  while deserialization reconstructs or validates domain objects.
- In the live HTTP run, the server was started on `127.0.0.1:5001` with
  `USER_FILE` pointed at the Chapter 4 CSV and stopped after the use cases.
  `/health` returned 200 with two users. `/whoami` with
  `noriko:Hunter2` returned 200 and Noriko's JSON representation. The same
  endpoint with a wrong password returned 401 `{"message":"Unknown User"}`.
- A `Bearer abc` Authorization header returned 500 instead of 401: the decorator
  unconditionally base64-decodes `credentials`, so it does not first verify
  that `auth_type` is `BASIC` or safely handle malformed credential text.
- `pattern_matching.py` demonstrates anchored/unanchored matching, character
  classes, quantifiers, groups, and named captures. Email matching uses
  `re.match` rather than a full-string match, so it can accept a prefix of a
  longer string unless the pattern supplies its own end anchor.
- `distances.py` implements haversine-style nautical-mile calculations and
  fixed-width string formatting. The Cambridge distance differs only at
  binary floating-point display precision in Python 3.14.
- `contacts.py` shows `__dict__` JSON serialization and custom JSON encoding/
  decoding through `JSONEncoder.default` and `object_hook`. The decoded object
  ignores the serialized `full_name` field and reconstructs it from first and
  last names.
- `code_scanner.py` compares text partitioning and AST statement counting.
  Its doctest is cwd-sensitive: `base = Path.cwd().parent` must mean the
  repository root, so running from `ch_09\src` makes the Chapter 2 target
  `ch_09\ch_02` and produces zero counts.
- `url_poll.py` has a broken serialization example and a custom state example:
  the live `Timer` is removed for pickle state, while `__setstate__` schedules
  a replacement timer. The fixed example starts a timer during unpickle and
  uses `setDaemon`, which is deprecated in favor of setting `daemon`.
  In Python 3.14, Timer serialization fails on `_contextvars.Context`, not
  the lock shown in the older doctest.
- `classifier.py` combines CSV-backed users, role values, Werkzeug password
  hashing, Flask Basic Auth, JSON responses, and an HTTP 401 error handler.
  `valid_password` should guard `self.password is not None` before passing it
  to `check_password_hash`; malformed base64 or credentials without `:` can
  raise before `NotAuthorized` is returned.
- `model.py` provides CSV, JSON, NDJSON, validating-NDJSON, and YAML iris
  readers. The CSV reader variants differ in whether they supply field names
  through `DictReader` or construct dictionaries manually.
- `IRIS_SCHEMA` uses a 2019-09 hyper-schema identifier while its reader uses
  `Draft7Validator`; the resulting validator is also not actually used as a
  Draft 2019-09 validator. `species` is omitted from `required`, and the schema
  allows extra properties. Invalid records are printed to stdout rather than
  raising or carrying a typed validation error.
- `ValidatingNDJSONIrisReader` uses JSON Schema validation on each line,
  skips invalid records, and returns valid records lazily. JSON and YAML
  readers load one document stream, whereas NDJSON processes one line at a
  time.
- `data_conversion.py` is a thin format adapter: CSV rows become floats plus
  species strings, then become JSON arrays, NDJSON records, or YAML documents.
  It writes at the repository root, so the script's behavior depends on the
  process working directory under `ch_09`.
- Chapter 9 retains the Iris k-NN model and adds serialization-oriented
  boundaries around model data, readers, passwords, JSON objects, pickle
  state, and URL polling. Its pytest suite covers reader implementations;
  it does not cover Flask endpoints or the custom pickle state examples.
