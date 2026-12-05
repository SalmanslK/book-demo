# Defects

## How to use it

1. **Add a row the day a defect is confirmed**, under [Open](#open), with the next `D<n>`.
2. **Put the id in the fixing commit's message.**
3. **When it is fixed:** move the full row to [`archive/defects-closed.md`](archive/defects-closed.md)
   and add a one-line entry to [Fixed](#fixed). Never delete a row; never reuse an id.

## Numbering

Ids are `D<n>`, never reused; how to take one is [the Book's rules for documents](../.claude/book/docs.md#ids--d-q).

## Open

**Sev**, in plain words: 🔴 critical, fix before anything else (security, data lost or wrong, a main flow
broken) · 🟠 high, fix before the next release · 🟡 medium, has a workaround · 🔵 low, minor.

| Id | Sev | Status | Type | Source | Defect | Where | Note |
|---|---|---|---|---|---|---|---|
| D1 | Medium | Open | bug | developer: loans #3 | Returning a book that is not on loan crashes with `StopIteration` instead of a clear refusal | `src/library/loans.py`, `give_back` | The FSD gives no message; the fix needs one ([Q2](open-questions.md#q2--what-does-returning-a-book-that-is-not-on-loan-say)) · *found 2026-11-28* |
| D2 | Medium | Open | spec-divergence | audit: FSD-5.2-R2 | The late fee has no cap; the FSD says at most 10.00 for one loan | `src/library/loans.py`, `give_back` | A loan 30 days late pays 15.00 · *found 2026-11-28* |

## Fixed

One line per fixed defect: id, what it was, and the commit that fixed it.
