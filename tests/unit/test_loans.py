from datetime import date, timedelta
from decimal import Decimal

import pytest

from library.catalogue import Catalogue
from library.errors import RuleError
from library.loans import Library

TODAY = date(2026, 11, 2)
ISBNS = ["9780441013593", "9780547928227", "9780451524935", "9780060935467"]


@pytest.fixture
def library():
    catalogue = Catalogue()
    for n, isbn in enumerate(ISBNS):
        catalogue.add(isbn, f"Book {n}", "An Author")
    lib = Library(catalogue)
    lib.register("ana@example.com", "Ana")
    return lib


def test_one_member_per_email(library):
    with pytest.raises(RuleError, match="A member with this email already exists."):
        library.register("ANA@example.com", "Ana again")


def test_a_loan_is_due_in_14_days(library):
    loan = library.borrow(ISBNS[0], "ana@example.com", TODAY)
    assert loan.due == TODAY + timedelta(days=14)


def test_a_book_on_loan_cannot_be_borrowed(library):
    library.borrow(ISBNS[0], "ana@example.com", TODAY)
    with pytest.raises(RuleError, match="This book is already on loan."):
        library.borrow(ISBNS[0], "ana@example.com", TODAY)


def test_a_member_has_at_most_3_books_on_loan(library):
    for isbn in ISBNS[:3]:
        library.borrow(isbn, "ana@example.com", TODAY)
    with pytest.raises(RuleError, match="You already have 3 books on loan."):
        library.borrow(ISBNS[3], "ana@example.com", TODAY)


def test_an_overdue_loan_stops_the_next_one(library):
    library.borrow(ISBNS[0], "ana@example.com", TODAY)
    with pytest.raises(RuleError, match="Return your overdue books first."):
        library.borrow(ISBNS[1], "ana@example.com", TODAY + timedelta(days=15))


def test_a_late_return_pays_50_cents_a_day(library):
    library.borrow(ISBNS[0], "ana@example.com", TODAY)
    loan = library.give_back(ISBNS[0], TODAY + timedelta(days=17))
    assert loan.fee == Decimal("1.50")
