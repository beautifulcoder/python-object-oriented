# Chapter 8 findings

Reviewed and validated with the repository `.venv` on Python 3.14.11.
The examples are preserved as written.

## Context managers and string joining

- `src/file_demo.py` demonstrates two context managers: `StringJoiner` uses
  `__enter__`/`__exit__`, while `joiner` uses a generator and
  `@contextmanager`. Both collect string fragments in a list and join them
  into `sj.result` on exit, including when the block raises. Returning `False`
  or letting the exception escape the generator propagates the exception.
- The list-and-join technique avoids repeatedly building a growing string;
  the `with` statement provides finalization, not that optimization. List
  appends can still resize the list, fragments may require their own
  allocations, and `join` creates the final string. The list and fragments
  remain referenced afterward. A plain list followed by `"".join(parts)` is
  sufficient when exit-time finalization is not needed.
- `StringJoiner("Hello")` initializes the list with individual characters;
  `extend("world")` also adds individual characters, unlike `append("world")`.
  `StringJoiner.result` is first set on exit, whereas `StringJoiner2` sets it
  initially and updates it on exit.
- Neither list subclass enforces string elements at runtime. If `join` fails
  during exception handling, its `TypeError` becomes the propagated exception
  and the original remains available as its context.

## Other examples

- `src/function_demo.py` demonstrates functions, bound methods, and callable
  objects as scheduler callbacks. Its heap orders tasks only by `scheduled`;
  equal-time tasks have no guaranteed insertion order, and `Task` equality
  also ignores callback, delay, and limit. Tests comparing `Task` instances
  therefore check only their scheduled time.
- The scheduler sleeps by differences in scheduled times, rather than using a
  clock to account for callback duration. Slow callbacks make later tasks late.
  A task with `limit <= 0` still runs once, and a nonpositive delay prevents
  repeats.
- `src/model.py` compares three train/test partition implementations. `partition`
  traverses its input twice and evaluates the rule twice for a re-iterable;
  it loses the testing pool with a one-shot iterator, despite accepting
  `Iterable`. Stateful or random rules can also give inconsistent pools.
  `partition_1` and `partition_1p` consume the iterable and evaluate the rule
  once per sample; the latter retains intermediate lists before wrapping.
  The index-based 80/75/67-percent rules are deterministic, not randomized
  or stratified.
- `src/parameters.py` covers positional-only and keyword-only arguments,
  captured default values, mutable defaults, variadic arguments, keyword
  option merging, and stdout redirection. The mutable default in `bad_default`
  is deliberately shared; `good_default` creates a list per omitted argument.
- `get_pages` only prints intended targets, but a URL with a non-root path
  such as `https://example.com/a` discards the host directory when joined
  with `Path`, because the URL path is rooted. This matters if the placeholder
  is expanded to write files.
- `doctest_everything` redirects its own prints, not child-process stdout;
  it also ignores subprocess return codes and replaces the child environment
  with only `PYTHONPATH`. Its `python3` executable may not be the active
  virtual-environment interpreter. The displayed command is not identical to
  the subprocess invocation.

## Validation

- `pytest -q -p no:cacheprovider ch_08\tests`: 6 passed, with one pytest
  collection warning caused by the wildcard pytest import in the test module.
- All four source doctest files passed with `ELLIPSIS`.
- Strict mypy reported 5 errors in `src/function_demo.py`: two redundant
  callback casts and three unused `type: ignore` comments.
- The tox configuration references missing `docs\examples.md` and
  `docs\case_study_8.md`, and lists `src\model.py` twice. Its `black src`
  command also modifies files, so the complete tox command was not run.
- Focused runtime checks confirmed the one-shot iterator partition issue,
  rooted URL target, and join failure masking an exception. Pytest covers
  scheduler behavior; other chapter examples rely primarily on doctests.
