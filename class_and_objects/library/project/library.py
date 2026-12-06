from project3.user import User


class Library:
    def __init__(self):
        self.user_records: list[User] = []
        self.books_available: dict = {}
        self.rented_books: dict = {}

    def get_book(self, author: str, book_name: str, days_to_return: int, user: User):
        if author in self.books_available and book_name in self.books_available[author]:
            user.books.append(book_name)
            self.books_available[author].remove(book_name)
            if not self.books_available[author]:
                del self.books_available[author]

            if user.username not in self.rented_books:
                self.rented_books[user.username] = {}

            self.rented_books[user.username][book_name] = days_to_return
            if user not in self.user_records:
                self.user_records.append(user)
            return f"{book_name} successfully rented for the next {days_to_return} days!"

        for books in self.rented_books.values():
            if book_name in books:
                days_left = books[book_name]
                return f'The book "{book_name}" is already rented and will be available in {days_left} days!'

    def return_book(self, author: str, book_name: str, user: User):
        if book_name in user.books:
            user.books.remove(book_name)
            self.rented_books[user.username].pop(book_name)

            if not self.rented_books[user.username]:
                del self.rented_books[user.username]

            if author not in self.books_available:
                self.books_available[author] = []
            self.books_available[author].append(book_name)
        else:
            return f"{user.username} doesn't have this book in his/her records!"