# Chapter 5 findings

Validated with the repository `.venv` on Python 3.14.11.

## Validation

- `python -m compileall -q ch_05\src` passed.
- The chapter modules' doctests mostly passed. `src/colors.py` has 3 help-text
  failures because Python 3.14 renders class/property help differently than
  the doctest output expects.
- Standalone chapter pytest passed with `PYTHONPATH=src`: 10 tests passed.
  The suite emits collection warnings from all tests using `from pytest import *`,
  which imports `TestShortLogReport` and makes pytest consider it as a test class.
- Strict mypy on `ch_05\src` found 12 errors in 4 source files:
  - `model.py`: a redundant cast, and `Any` returns from Minkowski and
    Minkowski_2 distance methods.
  - `colors.py`: an unused BeautifulSoup ignore, and a possible `None` result
    passed to `str.strip()` while parsing table cells.
  - `classifier.py`: `str | None` passed to `check_password_hash`, plus five
    unused `type: ignore` comments.
  - `archive_tweaker.py`: one unused `type: ignore` comment.

## Findings

- Chapter 5 compares functional and object-oriented implementations of a
  perimeter calculation. `shapes_1.py` uses tuples and module functions;
  `shapes_2.py` evolves `Polygon` into progressively richer object models,
  including constructor flexibility and tuple-to-`Point` adaptation.
- Properties demonstrate both implementations and their tradeoffs:
  Java-style getters/setters in `Color`, public attributes in `Color_Py`,
  validation with getters/setters in `Color_V`, and validated property access
  in `Color_VP`. `NorwegianBlue` and `NorwegianBlue_P` show property getter,
  setter, deleter, and help-text behavior.
- `WebPage.content` is lazy-cached data: the first access fetches and stores
  bytes, while later accesses reuse the cache. `AverageList` shows that a
  property can also expose behavior inherited from a built-in collection.
- The iris model extends the case study with purpose-aware samples:
  `KnownSample` can hold testing or training purpose and classification state,
  while `UnknownSample` is always classified as a prediction. Training,
  testing, and tuning remain coordinated by `TrainingData` and
  `Hyperparameter`.
- The k-NN implementation sorts distance/specimen pairs, takes the nearest
  `k` training samples, and uses a `Counter` majority vote to choose a species.
  The chapter shows multiple distance strategies, including Chebyshev,
  Minkowski/Euclidean/Manhattan, and Sorensen.
- `ZipReplace` is the concrete baseline for archive text replacement.
  `ZipProcessor` extracts the shared ZIP workflow and uses template-method
  hooks for matching and transformation; `TextTweaker` and `ImgTweaker`
  provide specialized behavior. Tests cover text replacement, nonmatching
  members, and image resizing.
- `User` and `Users` add role, password hashing, lazy CSV loading, save,
  lookup, and anonymous-user behavior to the Flask classifier. `authenticate`
  is a decorator that validates Basic Auth and stores the result in Flask's
  `g` namespace. `NotAuthorized` maps authentication failures to HTTP 401.
- `Config.USER_FILE` defaults to the relative path `data/users.csv`, resolved
  from the process working directory. Chapter 5 has no `data/users.csv`; the
  similarly named file is in chapter 4. The classifier tests seed the global
  user collection before lookup, so they bypass lazy file loading and do not
  catch this missing-file default.
- `SampleReader` adapts CSV input into `Sample` objects and wraps numeric
  conversion failures in `BadSampleRow`.
- `openapi.yaml` sketches classifier API contracts for loading training data,
  testing hyperparameters, and classifying samples, with Basic Auth and
  response schemas.
- Use OO when behavior and invariant state naturally belong together; use
  simple functions or data structures when a small algorithm does not require
  identity, lifecycle, or evolving internal state.
