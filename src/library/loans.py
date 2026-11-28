"""FSD §4 and §5: members, and the loans they take and return."""
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal

from library.catalogue import Catalogue
from library.errors import RuleError

LOAN_DAYS = 14                     # §5.1
MAX_ACTIVE_LOANS = 3               # §4.2
LATE_FEE_PER_DAY = Decimal("0.50") # §5.2


@dataclass
class Member:
    email: str
    name: str


@dataclass
class Loan:
    isbn: str
    email: str
    borrowed: date
    due: date
    returned: date | None = None
    fee: Decimal = Decimal("0")


class Library:
    def __init__(self, catalogue: Catalogue) -> None:
        self.catalogue = catalogue
        self._members: dict[str, Member] = {}
        self._loans: list[Loan] = []

    def register(self, email: str, name: str) -> Member:
        """§4.1: one member per email address."""
        key = email.strip().lower()
        if key in self._members:
            raise RuleError("A member with this email already exists.")
        member = Member(key, name.strip())
        self._members[key] = member
        return member

    def active_loans(self, email: str) -> list[Loan]:
        return [loan for loan in self._loans if loan.email == email and loan.returned is None]

    def borrow(self, isbn: str, email: str, today: date) -> Loan:
        """§5.1, with the limits of §4.2 and §5.3."""
        if self.catalogue.get(isbn) is None:
            raise RuleError("There is no book with this ISBN.")
        if any(loan.isbn == isbn and loan.returned is None for loan in self._loans):
            raise RuleError("This book is already on loan.")
        active = self.active_loans(email)
        if any(loan.due < today for loan in active):
            raise RuleError("Return your overdue books first.")
        if len(active) >= MAX_ACTIVE_LOANS:
            raise RuleError("You already have 3 books on loan.")
        loan = Loan(isbn, email, today, today + timedelta(days=LOAN_DAYS))
        self._loans.append(loan)
        return loan

    def give_back(self, isbn: str, today: date) -> Loan:
        """§5.2: the return date, and the late fee for each day past the due date."""
        loan = next(loan for loan in self._loans if loan.isbn == isbn and loan.returned is None)
        loan.returned = today
        late_days = max(0, (today - loan.due).days)
        loan.fee = LATE_FEE_PER_DAY * late_days
        return loan
