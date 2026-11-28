# Lending Library Demo

A made-up lending library, built to try the [Book plugin](https://github.com/SalmanslK/book-plugin) on a real
Book: a client's specification (`requirements/fsd/`), two feature plans, a requirements register, an open
defect and question, and a small Python app with its tests. The product, the people and the data are
invented. It has some gaps on purpose, for the skills to find: try `/book:fact-check loans`,
`/book:raise`, `/book:self-review` or `/book:flow`.

## First steps in a fresh clone

Switch the git hooks on, once per clone — they run the Book's checks on every commit:

```sh
git config core.hooksPath .githooks
```

Then check the Book is set up: `python3 devtools/book.py verify`.

## Running and building

Python 3.11+ and git, plus pytest (`pip install pytest`). There is no server to run: the app is the
`library` package in `src/`. Test it with `python -m pytest`.
