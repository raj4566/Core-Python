# TODO: Define the checkout book function that takes a book title and a list of available books
from matplotlib.style import available


def checkout_book(book_title ,available_books):
    if book_title in available_books:
        available_books.remove(book_title)

# TODO: Define the return book function that takes a book title and a list of available books
def return_book(book_title , available_books):
    if book_title not in available_books:
        available_books.append(book_title)
# TODO: Define the view books function that takes a list of available books and prints them
def view_books(available_books) :
    print("Available books:",available_books)

available_books= [ 'Harry Potter', '1984', 'Pride and Prejudice']
view_books (available_books)
checkout_book('Harry Potter', available_books)
view_books (available_books)
return_book('Harry Potter', available_books)
view_books(available_books)