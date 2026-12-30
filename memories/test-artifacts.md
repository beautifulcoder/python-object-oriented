# Test artifact locations

## Chapter 5 archive-tweaker tests

- `ch_05\tests\test_archive_tweaker.py` creates each archive under pytest's
  `tmp_path` fixture and changes the working directory to that temporary path.
- On Windows, pytest places these directories beneath
  `%TEMP%\pytest-of-<username>\pytest-<run-id>\`. Each test gets a directory
  such as `test_zip_replace0`, `test_text_tweaker0`, or `test_image_tweaker0`.
- Each test creates `test.zip`. The archive tweaker renames the original to
  `test.zip.old` and writes the transformed archive back to `test.zip`.
- These are pytest-managed temporary artifacts, not files under the repository.
  Pytest may retain temporary directories according to its `tmp_path`
  retention settings. Windows may clean `%TEMP%` according to Storage Sense
  settings, but that is not guaranteed. For a future cleanup, inspect the
  current pytest temp root and remove only the relevant test directories after
  confirming their contents.

## Other test-generated files

A scan of the chapter test suites found other filesystem artifacts, also
created under `tmp_path` rather than in the repository:

- Chapters 4 and 5 write temporary `users.csv` files; chapter 5 also writes
  sample Iris data files.
- Chapter 9 reader tests create CSV, JSON, NDJSON, and YAML data files.
- Chapter 12 tests create a gross-sales CSV and temporary UML/image fixtures.
- Chapter 13 checksum tests create source/checksum files and an `(old)`
  checksum backup. The fixture removes the source and current checksum, but
  leaves the backup in pytest's temporary directory.
- Chapter 14 search tests create temporary source files and directories.

These paths are managed by pytest's `tmp_path` fixture and follow the same
temporary-root/retention behavior described above. No repository-local test
output was identified in this scan.

Do not record machine-specific usernames or absolute temp paths here; use the
environment-variable pattern above.
