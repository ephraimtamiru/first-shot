from datetime import datetime, timedelta 
import json
class Book:
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.available = True
        self.borrow_date = None
        self.due_date = None 
    def display_info(self):
        status = "Available" if self.available else "Borrowed"
        print(f"ID:{self.book_id}|{self.title} by {self.author}|{status}")
    def mark_borrowed(self):
        self.available = False
        self.borrow_date =  datetime.today().strftime("%Y-%m-%d")
        self.due_date = (datetime.today() + timedelta(days=7)).strftime("%Y-%m-%d")
    def mark_returned(self):
        self.available = True
        self.borrow_date = None
        self.due_date = None
    def to_dict(self):
        book_dictionary = {
            "title":self.title,
            "author":self.author,
            "book ID":self.book_id,
            "Available":self.available,
            "Borrow date":self.borrow_date,
            "Due date":self.due_date
        }
        return book_dictionary
class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = []
    def borrow_book(self, book):
        if len(self.borrowed_books)>=3:
            print("Can't borrow more than three books.")
            return False
        self.borrowed_books.append(book.book_id)
        return True
    def return_book(self,book):
        if book.book_id not in self.borrowed_books:
            return False
        self.borrowed_books.remove(book.book_id)
        return True
    def display_user_info(self):
        print(f"User {self.name}|Borrowed book{self.borrowed_books}| user_id: {self.user_id}") 
    def to_dict(self):
        user_dictionary = {
            "name": self.name,
            "user id": self.user_id,
            "borrowed books": self.borrowed_books
        }
        return user_dictionary

class Library:
    def __init__(self):
        self.list_of_books = []
        self.list_of_user = []
        self.load_data() 
    def find_user(self, id):         # a helper method to avoid repitition of code.
        for user in self.list_of_user:
            if id == user.user_id:
                return user
        return None
    def find_book(self, title):
        for book in self.list_of_books:
            if book.title.lower() == title.lower():
                return book
        return None
    def find_book_by_title(self):
        title = input("enter title")
        for book in self.list_of_books:
            if book.title.lower() == title.lower():
                return book
        return print(f"{title} is not found in the list of books.")
    def add_book(self):
        title = input("Enter title:")
        author = input("Enter author:")
        book_id = len(self.list_of_books)+1

        book = Book(title, author, book_id)
        self.list_of_books.append(book)
        print("Book added successfully")
    def show_all_books(self):
        for book in self.list_of_books:
            book.display_info()

    def register_user(self):
        name = input("Enter user name: ")
        user_id = len(self.list_of_user)+1

        user = User(name, user_id)
        self.list_of_user.append(user)
        print("User registered successfully")
    def lend_book(self):
        user_id = int(input("Enter user ID: "))
        title = input("Enter book title: ")

        user = self.find_user(user_id)
        book = self.find_book(title)
        if not user:
            print("User not found! ")
            return
        if not book:
            print("Book not found!")
            return
        if not book.available:
            print("Book is not available.")
            return
        if user.borrow_book(book):
            book.mark_borrowed()
            print("Book borrowed successfully.")
        
    def accept_return(self):
        user_id = int(input("Enter user ID."))
        title = input("Enter book title.")

        user = self.find_user(user_id)
        book = self.find_book(title)

        if not user or not book:
            print("User or book not found.")
            return
        if book.book_id not in user.borrowed_books:
            print("This user did not borrow this book.")
            return
        
        if book.due_date:
            due_date = datetime.strptime(book.due_date, "%Y-%m-%d")
            if datetime.now() > due_date:
                print("This book is overdue!!!")
                return
        if user.return_book(book):    
            book.mark_returned()
            print("Book returned successfully.")
            return

    
    def save_data(self):
        books_data = [book.to_dict() for book in self.list_of_books]
        users_data = [user.to_dict() for user in self.list_of_user]

        with open("books.json","w") as f:
            json.dump(books_data, f,indent=4)
        with open("user.json","w") as f:
            json.dump(users_data, f,indent=4)

        print("Data saved successfully.")
        return

    def load_data(self):
        try:
            with open ("books.json","r") as f:
                books_data = json.load(f)
                for book in books_data:
                    new_book = Book(book["title"],book["author"],book["book ID"])
                    new_book.available = book["Available"]
                    new_book.borrow_date = book["Borrow date"]
                    new_book.due_date = book["Due date"]
                    self.list_of_books.append(new_book)


            with open("user.json","r") as f:
                users_data = json.load(f)
                for user in users_data:
                    new_user = User(user["name"], user["user id"], )
                    new_user.borrowed_books = user["borrowed books"]
                    self.list_of_user.append(new_user)
        except:
            print("Error while loading data.")

library = Library()

def main():
        

    while True:
        print("\n--- Smart Library Menu ---")
        print("1. Add Book")
        print("2. Register User")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search book")
        print("6. Show all book")
        print("7. Save data ")

        choice = input("Choose option:")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.register_user()
        elif choice == "3":
            library.lend_book()
        elif choice  == "4":
            library.accept_return()
        elif choice == "5":
            library.find_book_by_title()
        elif choice == "6":
            library.show_all_books()            
        elif choice == "7":
            library.save_data()
            break
        else:
            print("INVALID CHOICE!!!")

main()



