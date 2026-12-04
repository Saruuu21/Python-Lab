class publisher:
    def __init__(self, publisher_name):
        self.publisher_name = publisher_name

class book(publisher):
    def __init__(self, publisher_name, title, author):
        super().__init__(publisher_name)
        self.title = title
        self.author = author

class python(book):
    def __init__(self, publisher_name, title, author, price, no_of_pages):
        super().__init__(publisher_name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        print("Publisher Name:", self.publisher_name)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("No. of pages:", self.no_of_pages)

book1 = python("O'Reilly Media", "Learning Python", "Mark Lutz", 1200, 1648)
book1.display()

