from borrow_book import borrow_book 

def test_borrow_available_book():
    books = ["The Great Gatsby", "To Kill a Mockingbird", "Brave New World"]
    msg = borrow_book("To Kill a Mockingbird", books)
    assert msg == "You have borrowed 'To Kill a Mockingbird'."
    assert "To Kill a Mockingbird" not in books


def test_borrow_unavailable_book():
    books = ["Dune", "Foundation"]
    msg = borrow_book("The Lord of the Rings", books)
    assert msg == "Sorry, 'The Lord of the Rings' is not available."


def test_book_removed_after_borrow():
    books = ["Fahrenheit 451", "Animal Farm", "The Catcher in the Rye"]
    borrow_book("Animal Farm", books)                                           
    assert "Animal Farm" not in books
    assert sorted(books) == ["Fahrenheit 451", "The Catcher in the Rye"]


def test_empty_list():
    books = []
    msg = borrow_book("Neuromancer", books)
    assert msg == "Sorry, 'Neuromancer' is not available."