# Members and loans — Design

**Status:** `In progress` · **Owner:** Demo developer · **FSD:** §4, §5, §6 · **Checked against:** FSD V1 · **FE guide:** — · **Depends on:** Catalogue

Architecture rules come from [`../architecture.md`](../architecture.md) and are not restated here.

## 1. What the FSD says

- **§4.1 Register:** "One member per email address, ignoring case: 'A member with this email already exists.'"
- **§4.2 Loan limit:** "A member has at most 3 books on loan at once. A fourth is refused with 'You already
  have 3 books on loan.'"
- **§5.1 Borrow:** "A loan lasts 14 days from the day the book is borrowed. A book already on loan cannot be
  borrowed: 'This book is already on loan.'"
- **§5.2 Return:** "A book returned after its due date pays a late fee of 0.50 for each day late, up to
  10.00 for one loan."
- **§5.3 Overdue members:** "A member with an overdue book cannot borrow another: 'Return your overdue books
  first.'"
- **§6 Overdue report:** "The librarian sees every overdue loan: the book, the member, the due date and the
  days late, the most overdue first."

The FSD does not say whether a loan can be renewed: [Q1](../open-questions.md#q1--can-a-member-renew-a-loan).

## 3. Domain model

`Member` (email, name) and `Loan` (ISBN, email, borrowed, due, returned, fee), held by `Library`. The
invariants: one member per email; one open loan per book; at most 3 open loans per member.

## 4. Flows

1. Borrow (§5.1): the book exists and is not on loan; the member has no overdue loan (§5.3) and fewer
   than 3 open loans (§4.2); the loan is due in 14 days.
2. Return (§5.2): record the date; the fee is 0.50 for each day past the due date, at most 10.00.
3. Overdue report (§6): every open loan past its due date, the most overdue first.

## 5. Where each class lives

`src/library/loans.py`; the overdue report gets `src/library/reports.py`.

## 9. Tasks

| # | Task | FSD | Role | Status | Jira | PR | Merged |
|---|---|---|---|---|---|---|---|
| 1 | Register a member, one per email | §4.1 | BE | Built | — | — | 2026-11-28 |
| 2 | Borrow, with the loan limit and the overdue stop | §4.2, §5.1, §5.3 | BE | Built | — | — | 2026-11-28 |
| 3 | Return, with the late fee | §5.2 | BE | Built | — | — | 2026-11-28 |
| 4 | The overdue report | §6 | BE | Not started | — | — | — |
