class Book:
    def __init__(self, title, author, quantity=1):
        self.title = title
        self.author = author
        self.quantity = quantity


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):

        for book in self.books:
            if book.title == title and book.author == author:
                book.quantity += 1
                return

        self.books.append(Book(title, author))

    def user_take_book(self, title, author):
        for book in self.books:
            if book.title == title and book.author == author:
                if book.quantity > 0:
                    book.quantity -= 1
                    print(f"Взято книгу: {title} ({author})")
                    return
                else:
                    print(f"Книги {title} ({author}) вже немає в наявності!")
                    return
        print(f"Книги {title} ({author}) не знайдено!")

    def show_books(self):
        if not self.books:
            print("Бібліотека порожня.")
        else:
            print("Книги у бібліотеці:")
            for book in self.books:
                print(f"{book.title} by {book.author} (Кількість: {book.quantity})")

lib = Library()

lib.add_book("Кобзар", "Шевченко")
lib.add_book("Кобзар", "Шевченко")
lib.add_book("1984", "Орвелл")
lib.add_book("1984", "Інший автор")

lib.show_books()
print("")

lib.user_take_book("Кобзар", "Шевченко")
lib.user_take_book("1984", "Орвелл")
lib.user_take_book("1984", "Орвелл")

print("")
lib.show_books()