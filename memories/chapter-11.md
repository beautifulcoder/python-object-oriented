# Chapter 11 findings

Reviewed `ch_11`, covering the Decorator, Observer, Strategy, Command,
State, and case-study patterns. Validation used the repository `.venv` on
Python 3.14.11.

## Summary

- `src/decorations.py` demonstrates function decorators in three forms:
  logger-style wrappers, timing wrappers, and a callable logger object.
  `functools.wraps` preserves wrapped metadata, and decorators can be stacked
  so argument logging and timing compose in one call.
- `src/dice.py` uses the Command pattern: `Roll`, `Drop`, `Keep`, `Plus`, and
  `Minus` are adjustment objects applied in sequence to a `Dice` receiver.
  `Dice.from_text()` also provides the parser and maps text adjustments to
  command classes.
- `src/inventory.py` demonstrates Observer with a protocol for callable
  observers. `ZonkHandHistory` mutates state and notifies all attached
  observers; history persistence and three-pair detection are independent
  observers.
- `src/image_filler.py` demonstrates Strategy through interchangeable tiled,
  centered, and scaled background algorithms selected by `Resizer`.
- `src/dice_server.py` demonstrates layered decorators/Command-style
  wrappers: `ZipRoller` adds gzip encoding and `LogRoller` adds logging around
  the underlying dice-rolling callable.
- `src/nmea_states.py` and `src/nmea_states_2.py` demonstrate two State
  implementations for parsing NMEA sentences. The first stores state with
  the `Message`; the second uses shared singleton-style state objects and
  explicitly calls `enter()` on transitions.
- `src/model.py` applies the tuning-command idea to k-NN: `TestCommand`
  captures a hyperparameter configuration and testing set, executes it, and
  returns quality/timing measurements.
- `src/zonk_score.py` is a bonus Zonk rules module for pattern commands;
  it is not exercised by the normal pytest suite.

## Most interesting OOP example

- The NMEA State implementation in `src/nmea_states.py` is the strongest
  example of object-oriented design in the chapter.
- `Reader` delegates each byte to the current state object: `Waiting`,
  `Header`, `Body`, `Checksum`, or `End`. Each state handles input and returns
  the next state, while `Message` owns the parsed body and checksum data.
- It demonstrates polymorphic state behavior, state transitions without a
  large conditional chain, separation of state rules from message data, and
  runtime delegation through a shared `NMEA_State` interface.
- `src/nmea_states_2.py` provides a useful comparison: shared singleton-style
  state objects replace per-message state instances, with `enter()` handling
  transition setup.

## Validation

- With `PYTHONPATH=src`, Chapter 11 pytest passed: 14 tests passed.
- Running pytest without `PYTHONPATH=src` fails collection because the chapter
  relies on the tox configuration to add `src` to `PYTHONPATH`.
- Module doctests pass with `-o ELLIPSIS` for all listed source and bonus
  doctest targets.
- Strict mypy found 9 errors, all in `src/image_filler.py`. Pillow is typed
  as `PIL.Image` instead of `PIL.Image.Image`, the existing import ignore is
  unused, and `show()` is then unavailable on the resulting type.
- The pyproject tox configuration references missing `docs/examples.md`;
  `LICENSE.txt` is also relative to the chapter directory, but only the root
  repository has `LICENSE`. There is no Chapter 11 `boat.png`, so the
  `image_filler.main()` example cannot run as checked in.

## Findings and risks

- `src/model.py`: `Euclidean.distance` incorrectly passes
  `(delta ** 2)` into `math.hypot`. `hypot` then square-sums those squared
  values, effectively mixing and over-weighting the coordinates. It should
  pass the four raw absolute/normal differences to `hypot`, or compute
  `sqrt(sum(delta * delta))`.
- `tests/test_socket_server.py`: `test_main_2` calls `socket_server.main_1()`
  instead of `main_2()`, so it does not test the `LogSocket` branch.
- Test collection emits five pytest warnings because the test modules use
  `from pytest import *`, importing `TestShortLogReport` into the test
  namespace. Explicit pytest imports/fixtures would avoid this noise.
- `README.md` lists Singleton as a chapter topic, but the source tree has no
  explicit Singleton/Borg implementation or validation; only the shared-state
  state objects in `nmea_states_2.py` are singleton-like.
- `src/dice.py` uses `dice_pattern.match()` with no anchor or full-match
  validation, and its `(?P<a>[dk+-]\d+)*` syntax may permit malformed parsing
  to be accepted more broadly than expected.
- `src/model.py` partitioning uses Python object hashes, so
  `partition_2()` bucket assignment remains hash-seed-dependent despite a
  tox `PYTHONHASHSEED=0` setting. That setting is not guaranteed to affect
  every direct invocation.
- `src/nmea_states.py` yields a valid message whenever `buffer.valid` is true
  after a byte. There is no explicit end-of-stream flush or handling for
  trailing bytes after checksum completion, beyond the current state machine.
