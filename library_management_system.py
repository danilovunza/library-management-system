"""
Library Management System

Author: Danilo Vunza
Course: COSC 1437

Description:
A library management system built using
object-oriented programming concepts.
"""


class Book:

    def __init__(self, title, author):

        self.title = title

        self.author = author

        self.is_borrowed = False


class Member:

    def __init__(self, name, member_id):

        self.name = name

        self.member_id = member_id


class Library:

    def __init__(self):

        self.books = []

        self.members = []

    def add_book(self, title, author):

        book = Book(title, author)

        self.books.append(book)

        print("\nBook added successfully.")

    def search_book(self, title):

        for book in self.books:

            if book.title.lower() == title.lower():

                print("\nBook Found")

                print(f"Title : {book.title}")

                print(f"Author: {book.author}")

                if book.is_borrowed:

                    print("Status: Borrowed")

                else:

                    print("Status: Available")

                return

        print("\nBook not found.")

    def borrow_book(self, title):

        for book in self.books:

            if book.title.lower() == title.lower():

                if book.is_borrowed:

                    print(
                        "\nBook is already borrowed."
                    )

                else:

                    book.is_borrowed = True

                    print(
                        "\nBook borrowed successfully."
                    )

                return

        print("\nBook not found.")

    def return_book(self, title):

        for book in self.books:

            if book.title.lower() == title.lower():

                if not book.is_borrowed:

                    print(
                        "\nBook was not borrowed."
                    )

                else:

                    book.is_borrowed = False

                    print(
                        "\nBook returned successfully."
                    )

                return

        print("\nBook not found.")

    def display_books(self):

        print("\nLIBRARY BOOKS")

        print("-" * 50)

        if len(self.books) == 0:

            print("No books available.")

            return

        for book in self.books:

            status = "Borrowed"

            if not book.is_borrowed:

                status = "Available"

            print(
                f"{book.title} | "
                f"{book.author} | "
                f"{status}"
            )


def display_menu():

    print("\n" + "=" * 50)

    print("LIBRARY MANAGEMENT SYSTEM")

    print("=" * 50)

    print("1. Add Book")

    print("2. Search Book")

    print("3. Borrow Book")

    print("4. Return Book")

    print("5. View Books")

    print("6. Exit")

    print("=" * 50)


def main():

    library = Library()

    library.add_book(
        "Python Programming",
        "John Smith"
    )

    library.add_book(
        "Data Structures",
        "Sarah Johnson"
    )

    while True:

        display_menu()

        choice = input(
            "Select an option: "
        )

        if choice == "1":

            title = input(
                "Enter book title: "
            )

            author = input(
                "Enter author name: "
            )

            library.add_book(
                title,
                author
            )

        elif choice == "2":

            title = input(
                "Enter title to search: "
            )

            library.search_book(title)

        elif choice == "3":

            title = input(
                "Enter title to borrow: "
            )

            library.borrow_book(title)

        elif choice == "4":

            title = input(
                "Enter title to return: "
            )

            library.return_book(title)

        elif choice == "5":

            library.display_books()

        elif choice == "6":

            print(
                "\nThank you for using the system."
            )

            break

        else:

            print(
                "\nInvalid option."
            )


main()
