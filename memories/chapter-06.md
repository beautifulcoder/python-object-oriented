# Chapter 6 findings

Validated with the repository `.venv` on Python 3.14.11.

## Validation

- `python -m compileall -q ch_06\src ch_06\tests` passed.
- Standalone chapter pytest passed with `PYTHONPATH=src`: 7 tests passed.
  The suite emits collection warnings from all tests using `from pytest import *`,
  which imports `TestShortLogReport` and makes pytest consider it as a test class.
- The source doctests mostly passed. Under Python 3.14, exact tracebacks differ
  in `src/dice.py` and `src/media_model_2.py`; the examples use ellipsis but
  not the newer detailed ABC instantiation text.
- `src/dict_ext.py` cannot be imported or doctested on Python 3.14 because
  `collections.Hashable` was removed; it imports `Hashable` at
  `src/dict_ext.py:9`.
- Strict mypy on `ch_06\src` found 13 errors in 4 source files:
  - `dict_ext.py`: removed `collections.Hashable` import.
  - `lookup_mapping.py`: unsafe `bisect_left` key typing and `key ==` returns
    `Any` rather than a concrete `bool`.
  - `model.py`: an unused jsonschema ignore, missing PyYAML stubs, and `Any`
    returns from two distance methods.
  - `classifier.py`: `str | None` passed to `check_password_hash` and five unused
    Flask-related `type: ignore` comments.

## Findings

- Chapter 6 demonstrates abstract base classes at several levels: `Die` and
  `Dice` use `abc.ABC` and `@abstractmethod`, `MediaLoader` combines abstract
  methods with an abstract property, and metaclass subclassing is shown through
  `DieMeta` and `DieLog`.
- `OddIntegers` demonstrates structural protocol adoption: defining
  `__contains__` is enough for Python's `Container` subclass checks and
  `isinstance` behavior.
- The dice example demonstrates operator overloading across normal, reflected,
  and augmented operations. `DDice` keeps immutable-style operations on `+`
  and `*`, while `+=` mutates the existing object and handles both die classes
  and integer adjustments.
- `Die.__mul__` and `Die.__rmul__` show a concise exercise hint, but a die
  multiplied by an integer delegates to `DDice(type(self)) * other`.
- `D8.roll` currently returns 0 through 7 with `int(random.random() * 8)`,
  unlike an ordinary eight-sided die. The doctest's D8 distribution therefore
  codifies 0-7 instead of 1-8; the implementation and expectation are both
  inconsistent with the type's apparent range.
- `Lookup` is a read-only `Mapping` backed by sorted key/value lists and binary
  search. It is not a mutable dictionary; item assignment is intentionally
  unsupported.
- `Lookup.__contains__` and `Lookup.__getitem__` access `key_list[index]`
  without checking that the result is in range. A key after the last key can
  raise `IndexError` instead of producing a normal `False` or `KeyError`.
- `NoDupDict` enforces duplicate rejection in `__setitem__`, but Python dict
  construction and `dict.update()` bypass `__setitem__`, so construction and
  update can still introduce duplicates. The module explicitly documents both
  as non-working cases.
- `dict_ext.py` should import `Hashable` from `collections.abc` for Python 3.14;
  `Dict` and `typing.Tuple`/`typing.Dict` are also legacy-style annotations
  in this chapter example.
- `Minkowski_2` separates the distance exponent from a callable reduction
  function, allowing combinations such as Manhattan and Euclidean through
  subclass state rather than separate implementations.
- The Iris model partitions raw sample dictionaries into training and testing
  objects. `ShufflingSamplePartition` performs a one-time random split and
  lazily converts rows; `CountingDealingPartition` alternates in a fixed ratio;
  `BucketedDealingPartition_80` also moves duplicate testing candidates into
  training.
- `DebuggingOnly` is a context manager that captures stdout and restores it on
  exit. It prints captured lines only when an exception exits the block, and
  suppresses neither success output nor exceptions.
