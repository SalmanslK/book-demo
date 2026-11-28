# Catalogue — Design

**Status:** `Built` · **Owner:** Demo developer · **FSD:** §3 · **Checked against:** FSD V1 · **FE guide:** — · **Depends on:** nothing

Architecture rules come from [`../architecture.md`](../architecture.md) and are not restated here.

## 1. What the FSD says

- **§3.1 Add a book:** "The ISBN is 13 digits; otherwise the message is 'An ISBN is 13 digits.' The ISBN
  is unique; a second book with the same ISBN is refused with 'A book with this ISBN already exists.'"
- **§3.2 Search:** "Anyone can search by part of a title or of an author's name. Search ignores upper and
  lower case."

## 3. Domain model

`Book` (ISBN, title, author), held by `Catalogue`, keyed by ISBN. The invariant: one book per ISBN.

## 4. Flows

1. Add: check the ISBN is 13 digits (§3.1), then that it is new (§3.1), then keep the book.
2. Search: compare the text, case-folded, with each title and author (§3.2).

## 5. Where each class lives

`src/library/catalogue.py`.

## 9. Tasks

| # | Task | FSD | Role | Status | Jira | PR | Merged |
|---|---|---|---|---|---|---|---|
| 1 | Add a book, with the ISBN rules | §3.1 | BE | Built | — | — | 2026-11-28 |
| 2 | Search by title or author | §3.2 | BE | Built | — | — | 2026-11-28 |
