def borrow_book(book_title: str, available_books: list[str]) -> str:
    if book_title in available_books:
        available_books.remove(book_title)
        return f"You have borrowed '{book_title}'."
    else:
        return f"Sorry, '{book_title}' is not available."