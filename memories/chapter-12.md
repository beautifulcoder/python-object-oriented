# Chapter 12 findings

Reviewed `ch_12`, covering the Adapter, Facade, Flyweight, Abstract Factory,
Composition, and Template patterns.

## Summary

- The most interesting design-pattern example is the Composite
  implementation in `src/file_system.py`. `Folder` and `File` implement the
  shared `Node` interface, allowing recursive copy, move, remove, tree
  rendering, and DOT operations to work uniformly across the hierarchy.
  `src/ordered_list.py` is a close second as a document-rendering Composite
  where `OrderedList`, `ListItem`, and `Text` share `render()`.
- `src/age_computation.py` demonstrates the Adapter pattern for two
  incompatible interfaces: string-based age calculation and `datetime.date`
  values. `IntervalAdapter` lazily creates a `TimeSince` adapter and replaces
  it when the log starting time changes.
- `src/car_sales.py` implements the Template pattern with `QueryTemplate`.
  Subclasses supply SQL and result headers; the base class controls connect,
  query, and output sequencing. `SalesGrossQuery` also demonstrates output
  redirection to a dated CSV file.
- `src/gps_messages.py` combines Flyweight-style message objects with a
  factory. `Point` and message instances store parsed NMEA data, while
  `message_factory()` creates one of several message subtype objects.
  `src/gps_message_slots.py` compares the same design using `__slots__`.
- `src/card_games.py` demonstrates Abstract Factory with separate `Card`,
  `Hand`, and `Trick` families for Cribbage and Poker. `Game` depends on the
  abstract factory interface instead of game-specific classes.
- `src/file_system.py` demonstrates Composition through shared `Node`
  operations for files and folders, including recursive copy, remove, move,
  tree rendering, and Graphviz DOT output.
- `src/ordered_list.py` demonstrates a Composite-style rendered document
  tree: `OrderedList`, `ListItem`, and `Text` share a `render()` interface.
- `src/images.py` provides a Facade-like orchestration layer around PlantUML
  and Graphviz, while `FindUML` separates source discovery from rendering.

## Validation

- With `PYTHONPATH=src`, the Chapter 12 pytest suite passed all 15 tests.
- Collection emitted 3 warnings because all three test modules use
  `from pytest import *`, which imports `TestShortLogReport` from the
  pytest package into their namespaces.
- Module doctests pass for `age_computation.py`, `images.py`, `gps_messages.py`,
  `card_games.py`, `ordered_list.py`, and `file_system.py`.
- `gps_message_slots.py` has 2 doctest failures under Python 3.14.11:
  Python's enhanced `AttributeError` text differs from the doctest output
  for blocked `__dict__` access and blocked slot assignments.
- Strict mypy checked 8 source files and found 1 error:
  `src/card_games.py:55`, `Hand.scoring()` is declared to return
  `list[Trick]` but is only `pass`, so it has an empty-body/ missing-return
  implementation. It should be abstract via `@abc.abstractmethod` or have a
  concrete default return.

## Findings and risks

- `src/card_games.py:43` formats `Suit` through `str(self.suit)`, but Python
  3.11+ `str, Enum` behavior produces `Suit.Spades` instead of `'♠'`.
  The Card doctest fails as a result. Card formatting should use
  `self.suit.value`, or `Suit` should override `__str__`.
- `src/card_games.py:238` determines a Poker straight by enumerating
  `Counter` insertion order instead of sorted distinct ranks. Reordered cards
  can change the result, and ace-low straights are not supported.
- `tests/test_cards.py:86` and `tests/test_cards.py:98` are both named
  `test_poker_hand_straight`, but the second test checks a flush and both
  duplicate the same 5-card data. There is no test covering an actual
  straight or an ace-low straight.
- `src/gps_messages.py:126` and `src/gps_message_slots.py:139` explicitly
  leave NMEA checksum verification as a TODO, so parsed fixes are accepted
  without validating the trailing checksum.
- `src/gps_messages.py:258` and `src/gps_message_slots.py:289` still create a
  new message object for every factory call; the Flyweight benefit is not
  realized until the suggested `functools.lru_cache` is added.
- `src/gps_messages.py` and `src/gps_message_slots.py` use weak references
  to their shared `Buffer`. A `Buffer` that is not retained externally makes
  every message lookup raise `RuntimeError("Broken reference")`, so message
  lifetime is coupled to a caller retaining the buffer.
- `src/images.py` hard-codes a Miniconda environment path and PlantUML/Graphviz
  installation layout. The Facade is therefore not portable across standard
  Python installations.
- `ch_12/pyproject.toml` identifies the project as `classifier`, not Chapter
  12, and its package/license metadata does not match the repository layout.
  It also references a missing `LICENSE.txt` and a commented-out
  `docs/examples.md` doctest target.
