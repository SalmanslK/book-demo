# Members and loans — requirements register

The FSD's requirements for members, loans and the overdue report, one row each
([the Book's rules](../../.claude/book/docs.md#requirements-register)). Plan: [loans.md](../plans/loans.md).

| Id | FSD | Requirement | Plan task | Tests | Status | Verified at | Note |
|---|---|---|---|---|---|---|---|
| FSD-4.1-R1 | §4.1 · V1 | One member per email, ignoring case: "A member with this email already exists." | loans #1 | tests/unit/test_loans.py::test_one_member_per_email | VERIFIED | — | |
| FSD-4.2-R1 | §4.2 · V1 | At most 3 books on loan: "You already have 3 books on loan." | loans #2 | tests/unit/test_loans.py::test_a_member_has_at_most_3_books_on_loan | VERIFIED | — | |
| FSD-5.1-R1 | §5.1 · V1 | A loan lasts 14 days | loans #2 | tests/unit/test_loans.py::test_a_loan_is_due_in_14_days | VERIFIED | — | |
| FSD-5.1-R2 | §5.1 · V1 | A book on loan cannot be borrowed: "This book is already on loan." | loans #2 | tests/unit/test_loans.py::test_a_book_on_loan_cannot_be_borrowed | VERIFIED | — | |
| FSD-5.2-R1 | §5.2 · V1 | A late return pays 0.50 a day | loans #3 | tests/unit/test_loans.py::test_a_late_return_pays_50_cents_a_day | VERIFIED | — | |
| FSD-5.2-R2 | §5.2 · V1 | The late fee is at most 10.00 for one loan | loans #3 | — | CONTRADICTED | — | D2: no cap in `give_back` |
| FSD-5.3-R1 | §5.3 · V1 | An overdue book stops the next loan: "Return your overdue books first." | loans #2 | tests/unit/test_loans.py::test_an_overdue_loan_stops_the_next_one | VERIFIED | — | |
| FSD-6-R1 | §6 · V1 | The overdue report: book, member, due date, days late, most overdue first | loans #4 | — | NOT_BUILT | — | |

## Untraced behaviour

| Id | Code | What it does | Status | Note |
|---|---|---|---|---|
