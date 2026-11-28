# Lending Library Demo

A made-up lending library, for trying the Book plugin: a catalogue of books, the members who borrow
them, their loans and late fees. Plain Python 3.11 with no dependencies, tested with pytest; the data
lives in memory and there is no server. Its users, in the FSD, are a librarian and the members.

What the product is: [docs/system-overview.md](docs/system-overview.md). How we build and **why each
rule exists**: [docs/architecture.md](docs/architecture.md).

## How these instructions are organised

**The Book's rules come first, the same in every project**, from `.claude/book/`; they are imported below
and changed only in the Book (`book upgrade` brings a new version). This file holds this project's own
rules after them. **Two more load when you work in their folder — read the one for
where you are before changing anything there:**

| Folder | Its rules |
|---|---|
| `docs/` | [`docs/CLAUDE.md`](docs/CLAUDE.md) — writing docs: current state vs archive, defects, questions, plans |
| `tests/` | [`tests/CLAUDE.md`](tests/CLAUDE.md) — what a feature must prove |

A nested `CLAUDE.md` this repository adds later gets a row here, and the number above changes with it.

@.claude/book/rules.md

# This project's own rules

## Layout

| Path | Contains |
|------|----------|
| `src/` | All application code. |
| `tests/` | All test projects. |
| `requirements/` | The client's documents, read-only snapshots (`requirements/read-me.txt`). |
| `docs/` | The Book: plans, the requirements register, defects and questions. |
| `devtools/` | The Book's command (`python devtools/book.py`), its checks and the guard. Never moved. |

## Branches

Promotion flows one way: work branches → `dev`, `main`. Work branches are cut from `origin/dev`;
a pull request goes into `dev`.

Nothing deploys: the demo has no server.

## Where knowledge lives — this project's documents

The Book's owner tables are in its rules above; a document this project adds has its row here.

| Topic | Owner |
|---|---|
| None yet | |

## Code rules

- **A rule the FSD states raises `RuleError` with the FSD's exact message**, so a test can match the text.
- **Money is `Decimal`, never `float`.**

## Building and testing

`python -m pytest` runs every test (pytest reads `pyproject.toml`). There is no CI: `sh devtools/checks/ci-local.sh`
runs the Book's checks and the tests before a pull request.

## Work tracker

No tracker: the plans' Tasks tables are the work list.

## Deploying

Nothing deploys: the demo has no DEV or QA server.
