import json

DATA_FILE = "book_store.json"


class BookItem:
    def __init__(self, code, name, writer, status="available"):
        self.code = code
        self.name = name
        self.writer = writer
        self.status = status

    def convert(self):
        return {
            "name": self.name,
            "writer": self.writer,
            "status": self.status
        }


class LibrarySystem:
    def __init__(self):
        self.collection = {}
        self.read_file()

    def read_file(self):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                for k, v in data.items():
                    self.collection[k] = BookItem(
                        k, v["name"], v["writer"], v["status"]
                    )
        except:
            self.collection = {}

    def write_file(self):
        temp = {k: b.convert() for k, b in self.collection.items()}
        with open(DATA_FILE, "w") as f:
            json.dump(temp, f, indent=4)

    def register_book(self):
        code = input("Enter Book Code: ")
        if code in self.collection:
            print("Book already exists.")
            return

        name = input("Enter Book Name: ")
        writer = input("Enter Author Name: ")

        self.collection[code] = BookItem(code, name, writer)
        self.write_file()
        print("Book registered successfully.")

    def find_book(self):
        key = input("Search by name/author: ").lower()
        found = False

        for book in self.collection.values():
            if key in book.name.lower() or key in book.writer.lower():
                print(f"{book.code} | {book.name} | {book.writer} | {book.status}")
                found = True

        if not found:
            print("No matching book found.")

    def borrow_book(self):
        code = input("Enter Book Code: ")
        if code in self.collection:
            if self.collection[code].status == "available":
                self.collection[code].status = "issued"
                self.write_file()
                print("Book issued.")
            else:
                print("Book already issued.")
        else:
            print("Invalid book code.")

    def submit_book(self):
        code = input("Enter Book Code: ")
        if code in self.collection:
            if self.collection[code].status == "issued":
                self.collection[code].status = "available"
                self.write_file()
                print("Book returned.")
            else:
                print("Book was not issued.")
        else:
            print("Invalid book code.")

    def summary(self):
        total = len(self.collection)
        issued = sum(1 for b in self.collection.values() if b.status == "issued")
        print("Total Books:", total)
        print("Issued Books:", issued)


system = LibrarySystem()

while True:
    print("\n=== Library Inventory Menu ===")
    print("1. Register New Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Library Report")
    print("6. Exit")

    option = input("Choose option: ")

    if option == "1":
        system.register_book()
    elif option == "2":
        system.find_book()
    elif option == "3":
        system.borrow_book()
    elif option == "4":
        system.submit_book()
    elif option == "5":
        system.summary()
    elif option == "6":
        print("System closed.")
        break
    else:
        print("Invalid choice.")
