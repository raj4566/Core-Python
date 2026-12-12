# TODO: Define the add book function that takes a book title and a list of available books
def add_book(book_title, available_books):
    if book_title not in available_books:
        available_books.append(book_title)
# TODO: Define the search book function that takes a book title and a list of available books
def search_book(book_title , available_books):
    if book_title in available_books:
        print(f"' {book_title}' is availabe in the library.")
    else:
        print(f"Sorry, '{book_title}' is not available in the library.")
# TODO: Define the view books function that takes a list of available books and prints them
def view_books(available_books):
    print("Available books:",available_books)

available_books = ['Harry Potter' , '1984', 'Pride and Prejudice']
view_books (available_books)
add_book( 'The Great Gatsby', available_books)
view_books (available_books)
search_book( '1984', available_books)
search_book( 'The Catcher in the Rye', available_books)