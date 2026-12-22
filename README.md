# open-pantry

**Developer preview · MIT**

## Purpose

Manage pantry quantities and restocking targets.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

```text\nstock tea 4 5\nuse tea 2\nshopping\nshow\nbackup\nquit\n```

The application saves state atomically in `open-pantry.json`. `backup` replaces the previous snapshot, and `restore` replaces the current state from that trusted local snapshot.

## Commands

`stock NAME COUNT TARGET`, `use NAME COUNT`, and `shopping`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

Whole quantities in a consistent unit per item. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

