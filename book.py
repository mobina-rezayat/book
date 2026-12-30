
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.readers = []

    def add_reader(self, name):
        if name not in self.readers:
            self.readers.append(name)
            print(f"{name} added successfully.")
        else:
            print(f"{name} is already in the readers list.")

    def get_info(self):
        return {
            "title": self.title,
            "author": self.author,
            "readers_count": len(self.readers)
        }

    def __str__(self):
        return (
            f"Book Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Number of Readers: {len(self.readers)}"
        )

    def __lt__(self, other):
        return self.pages < other.pages

book1 = Book("A1", "mark s", 200)
book2 = Book("B2", "Richard t", 400)

book1.add_reader("Ali")
book1.add_reader("Sara")
book1.add_reader("Ava")

book2.add_reader("Mobina")
book2.add_reader("Sara")
book2.add_reader("Sara")

print("\nBook 1 Information:")
print(book1.get_info())

print("\nBook 2 Information:")
print(book2.get_info())

print("\nBook 1:")
print(book1)

print("\nBook 2:")
print(book2)

print("\nComparison Result:")
if book1 < book2:
    print("Book 1 has fewer pages than Book 2.")
else:
    print("Book 1 does not have fewer pages than Book 2.")
