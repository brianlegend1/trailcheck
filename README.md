# Trailcheck

Find broken relative file links and images before sharing a Markdown folder.
Runs offline with Python 3.10+ and no extra packages.

From this directory, run `python trailcheck.py .` or replace the dot with a file or folder.
Each missing target is reported with its source file and line number.
Exit codes are 0 for clean, 1 for issues and 2 for input errors.

Checks simple inline links only. Skips URLs, root paths and common code spans
and fences. It does not validate heading anchors, reference links or nested parentheses.

Run `python -m unittest -v` to check changes. Please include a small Markdown
example with bug reports and a regression test with fixes.
