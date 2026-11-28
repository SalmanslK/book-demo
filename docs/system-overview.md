# Lending Library Demo — system overview

## What it is

A small library lends books to its members. The system keeps the catalogue, the members and their loans,
works out late fees, and tells the librarian which books are overdue. It is a made-up product for trying
the Book plugin.

## Vocabulary

- **Book:** a title in the catalogue, known by its 13-digit ISBN.
- **Member:** a person who borrows, known by their email address.
- **Loan:** one book lent to one member for 14 days.
- **Late fee:** 0.50 for each day a loan is returned late, up to 10.00.

## Users and roles

- **Librarian:** adds books, registers members, records loans and returns, sees the overdue report.
- **Member:** searches the catalogue.

## Main flows

1. The librarian adds books and registers members.
2. A member borrows a book; it is due in 14 days.
3. The member returns it; a late return pays a fee.
4. The librarian reads the overdue report.

## Systems it talks to

None: the data lives in memory.
