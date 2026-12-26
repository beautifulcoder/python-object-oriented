# Chapter 1 without Jupyter

The user prefers running examples from the CLI rather than using a Jupyter UI.
Do not convert the notebooks until requested.

Chapter 1 has two notebooks, `concept_image.ipynb` and
`distance_images.ipynb`. Their code can be converted to ordinary Python
scripts using Matplotlib without installing Jupyter.

When converting, remove the `%matplotlib` notebook magic, explicitly print
any results needed in the terminal, and save plots to files rather than
opening windows. Verify both scripts and their output after conversion.

## Findings from 2026-12-26

- Ran both notebooks with the repository `.venv` and an Agg Matplotlib
  backend, replacing `%matplotlib` and interactive `plt.show()` calls only
  for the run. No Jupyter conversion or source-file changes were made.
- Matplotlib was not installed in `.venv` initially. It was installed for
  verification; the chapter 1 `pyproject.toml` currently declares no runtime
  dependency for this notebook tooling.
- Both notebooks executed successfully. Generated concept, Euclidean,
  Manhattan, Chebyshev, and Sorensen PNG outputs were stored in the session
  files directory for this session.
- The conceptual distances are
  `[1.4142135623730951, 1.4142135623730951, 2.0, 3.1622776601683795,
  3.1622776601683795, 4.242640687119285]`.
- The k=3 example selects two circle points and one square point; k=5 has
  three square points and two circle points, matching the notebook text.
- Euclidean = `1.4142135623730951`, Manhattan = `2`, Chebyshev = `1`, and
  Sorensen = `0.13333333333333333` for the plotted points.
- Chapter 1 tox environment passed. Its pyproject describes the chapter as
  having no real tests, so this is not an executable test suite for the
  notebook examples.
