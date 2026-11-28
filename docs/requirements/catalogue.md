# Catalogue — requirements register

The FSD's requirements for the catalogue, one row each ([the Book's rules](../../.claude/book/docs.md#requirements-register)).
Plan: [catalogue.md](../plans/catalogue.md).

| Id | FSD | Requirement | Plan task | Tests | Status | Verified at | Note |
|---|---|---|---|---|---|---|---|
| FSD-3.1-R1 | §3.1 · V1 | An ISBN is 13 digits: "An ISBN is 13 digits." | catalogue #1 | tests/unit/test_catalogue.py::test_an_isbn_is_13_digits | VERIFIED | — | |
| FSD-3.1-R2 | §3.1 · V1 | An ISBN is unique: "A book with this ISBN already exists." | catalogue #1 | tests/unit/test_catalogue.py::test_an_isbn_is_unique | VERIFIED | — | |
| FSD-3.2-R1 | §3.2 · V1 | Search by part of a title or an author, ignoring case | catalogue #2 | tests/unit/test_catalogue.py::test_search_matches_part_of_a_title_or_an_author_in_any_case | VERIFIED | — | |

## Untraced behaviour

| Id | Code | What it does | Status | Note |
|---|---|---|---|---|
