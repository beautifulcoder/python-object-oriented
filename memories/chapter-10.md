# Chapter 10 findings

Reviewed the iterator examples in `ch_10`; validation used the repository
`.venv` on Python 3.14.11.

## Validation

- Standalone pytest passed: 1 placeholder test passed.
- `src/iterator_protocol.py` and `src/model.py` source doctests passed.
- `src/log_analysis.py` doctests cannot run as checked in because
  `ch_10\data` and the expected `sample.log`/`multiline.log` fixture files
  are absent. The doctest writes output under that directory.
- The pyproject tox configuration references missing
  `docs\examples.md` and `docs\case_study_10.md`, and declares
  `readme = "README.md"` even though Chapter 10 contains `README.rst`.

## Interesting example

- `src/log_analysis.py` is the strongest quick look: `warnings_filter`
  is a small generator that turns a stream of lines into parsed warning
  tuples, and later examples compose `map`, `filter`, named captures,
  generators, and `yield from` into progressively larger pipelines.
- `WarningReformat` shows the explicit iterator protocol:
  `__iter__` returns `self`, `__next__` advances file state, and exhaustion
  raises `StopIteration`.
- `extract_and_parse_g2` and `extract_and_parse_g3` are especially useful:
  they show lazy data pipelines for regex matching, record parsing, filtering
  warnings, and ISO timestamp conversion. `extract_and_parse_g4` presents the
  same pipeline in `map`/`filter` form.
- The generator pipeline does not materialize the log; it consumes lines as
  `writer.writerows` requests records. `file_extract` combines files lazily
  with `yield from warnings_filter(infile)`.
- `extract_and_parse_g` has a real edge case: its generator expression assumes
  every line containing `"WARN"` also matches the timestamp regex. A malformed
  or multiline record can make `pattern.match(line)` return `None`, then
  `.groups()` raises `AttributeError`. `extract_and_parse_g1` and `g2` handle
  this by matching and filtering `None` before extracting groups.

## Iterator protocol and k-NN

- `src/iterator_protocol.py` cleanly contrasts the protocol and usage:
  `CapitalIterable.__iter__` creates a fresh `CapitalIterator`, while the
  iterator owns the mutable index. Reusing a fresh iterable is reproducible;
  reusing an exhausted iterator is not. `iter(iterator)` works because
  `CapitalIterator` inherits `Iterator`, although the chapter comments out
  an explicit `CapitalIterator.__iter__` method.
- `src/model.py` adds iterator-oriented k-NN implementations:
  `k_nn_1` sorts every `(distance, sample)` pair, `k_nn_b` maintains a short
  bisect-sorted list, and `k_nn_q` uses `heapq.nsmallest` over a lazy
  `Measured` generator. This is a good compact comparison of memory/time
  tradeoffs.
- `partition_2` groups samples into hash buckets and uses
  `itertools.chain(*training_partitions)` to flatten per-bucket generator
  lists. Hash-seed-dependent bucket assignment means it is nondeterministic
  unless `PYTHONHASHSEED=0` is set, as the docstring warns.
- `Hyperparameter.test` uses a lazy generator for classification plus `map`
  for pass/fail values and `sum` for the result. It keeps only one test
  classification at a time conceptually, although testing data itself is
  retained as a list.
- `chebyshev` uses Minkowski with `m=1` and `summarize=max`; this makes
  the result the maximum per-coordinate difference for these four dimensions.
- `ch_10/tests/test_model.py` contains only a passing placeholder; meaningful
  chapter behavior is still covered by module doctests and is not covered by
  pytest.
