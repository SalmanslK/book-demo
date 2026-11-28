import pytest

from library.catalogue import Catalogue
from library.errors import RuleError


def test_an_isbn_is_13_digits():
    with pytest.raises(RuleError, match="An ISBN is 13 digits."):
        Catalogue().add("123", "Dune", "Frank Herbert")


def test_an_isbn_is_unique():
    catalogue = Catalogue()
    catalogue.add("9780441013593", "Dune", "Frank Herbert")
    with pytest.raises(RuleError, match="A book with this ISBN already exists."):
        catalogue.add("9780441013593", "Dune", "Frank Herbert")


def test_search_matches_part_of_a_title_or_an_author_in_any_case():
    catalogue = Catalogue()
    catalogue.add("9780441013593", "Dune", "Frank Herbert")
    catalogue.add("9780547928227", "The Hobbit", "J. R. R. Tolkien")
    assert [b.title for b in catalogue.search("HOBB")] == ["The Hobbit"]
    assert [b.title for b in catalogue.search("herbert")] == ["Dune"]
