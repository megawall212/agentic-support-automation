from database import setup_database
from tools import search_tickets
from tools import get_student_tickets
from tools import search_by_keyword
from tools import count_tickets

# get the sample database
setup_database()


#  category search
def test_search_tickets():
    results = search_tickets("WiFi")
    assert len(results) == 3


#  student ticket search
def test_student_tickets():
    results = get_student_tickets("Johnson")
    assert len(results) == 2

    for ticket in results:
        assert ticket[0] == "Johnson"


#  keyword search
def test_keyword_search():
    results = search_by_keyword("internet")
    assert len(results) == 2

    for ticket in results:
        assert "internet" in ticket[1].lower()


#  ticket count
def test_count_tickets():
    results = count_tickets()

    assert results == [
        ("WiFi", 3),
        ("Canvas", 2),
        ("GatorLink", 1)
    ]


# test a category that does not exist
def test_invalid_category():
    results = search_tickets("Parking")
    assert results == []


# test a student that does not exist
def test_unknown_student():
    results = get_student_tickets("Unknown")
    assert results == []


# also test uppercase keyword
def test_uppercase_keyword():
    results = search_by_keyword("INTERNET")
    assert len(results) == 2