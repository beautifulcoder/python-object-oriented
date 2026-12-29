# Chapter 3 findings

Validated with the repository `.venv` on Python 3.14.11.

## Validation

- `python -m compileall -q ch_03\src` passed.
- Doctests passed for `commerce.py`, `commerce_naive.py`, `model.py`, and
  `media_model_1.py` with ellipsis support.
- Strict mypy reported 6 errors in 2 of the 4 source files:
  - `commerce.py:26` and `commerce.py:59` contain unused `type: ignore`
    comments for `super().__init__(**kwargs)`.
  - `model.py:159` has an empty `Distance.distance()` body.
  - `model.py:354` has an empty `Minkowski_2.reduction()` abstract
    implementation.
  - `model.py:276` and `model.py:358` return `Any` through the Minkowski
    distance implementations.

## Findings

- Chapter 3 demonstrates inheritance at four levels: built-in extension,
  overriding with `super()`, multiple inheritance, and the diamond problem.
- The cooperative `kwargs` version in `commerce.py` relies on the MRO:
  `Friend -> Contact -> AddressHolder -> object`. `Friend` forwards keyword
  arguments, and each mixin consumes its own fields before forwarding the
  remainder.
- The naive version in `commerce_naive.py` calls `Contact.__init__` and
  `AddressHolder.__init__` directly. This initializes fields but bypasses
  cooperative MRO behavior.
- The super-based diamond example in `commerce_naive.py` makes the base
  class's `call_me()` execute once. Directly named calls execute
  `BaseClass.call_me()` twice, illustrating why cooperative `super()` is
  safer for diamonds.
- `model.py` separates sample state, known/unknown variants, distance
  algorithms, hyperparameters, and training data through inheritance and
  composition. Distance implementations share the `Distance` interface.
- `Minkowski_2` is a more generic implementation than separate Euclidean,
  Manhattan, and Chebyshev classes: `m` controls the exponent and
  `reduction` chooses sum or max.
- `TrainingData.load()` reserves every fifth raw row as testing data and
  uses the remaining rows for training. `Hyperparameter.test()` uses the
  weak reference to the training data, assigns classifications, and
  calculates quality.
- `media_model_1.py` uses structural typing through `Playable`, while
  `AudioFile` provides shared inheritance for MP3, WAV, and OGG files.
- `Entertainment.play()` at `media_model_1.py:91` references `song.play`
  instead of calling `song.play()`. It is a real executable defect in the
  example, distinct from the intentional `doctest` coverage of file-format
  validation.
