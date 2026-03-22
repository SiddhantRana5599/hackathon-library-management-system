import json
from Members.members import Member
from Issue.issue import Issue
from Return.returned import Return
from Payment.payment import Payment
from Reports.report import Reports


class Book:
    def __init__(self):
        self.member = Member()
        self.issue = Issue()
        self.return_logic = Return() 
        self.payment = Payment()
        self.reports = Reports()
        self.menu()
    
    def menu(self):
        choice = input(''' 
                   Press 1. Add Books
                   Press 2. Edit Books information
                   Press 3. Manage Books Copies
                   Press Anything to Exit    
                       ''')
        
        if choice == '1':
            id = int(input("Enter book id "))
            title = input("Enter book title ")
            author= input("Enter book author ")
            subject = input("Enter book subject ")
            isbn = input("Enter book isbn ")
            price = float(input("Enter book price "))
            self.add_books(id,title,author,subject,isbn,price)
            
        elif choice == '2':
            self.edit_books_information()
            
        elif choice == '3':
            id = int(input("Enter copy id "))
            book_id = int(input("Enter book id "))
            rack = input("Enter rack ")
            status = bool(input('''Status of book 
                                If book is available (Y/N)
                                '''))
            
            self.manage_books_copies(id,book_id,rack,status)
        else:
            exit    
    
    def add_books(self,id,title,author,subject,isbn,price):
        books_info = [
                        {
                            "id": self.id,
                            "title":self.title,
                            "author":self.author,
                            "subject" : self.subject,
                            "isbn" : self.isbn,
                            "price" : self.price
                        }
                    ]
        with open("books.json","w") as file:
            json.dump(books_info,file)
    
    def edit_books_information(self,book_id):
        with open("books.json","r") as file:
            json.load(file)
            if self.book_id in file:
                title = input("Enter book title ")
                author= input("Enter book author ")
                subject = input("Enter book subject ")
                isbn = input("Enter book isbn ")
                price = float(input("Enter book price "))

                books_info = [
                        {
                            "id": self.id,
                            "title":self.title,
                            "author":self.author,
                            "subject" : self.subject,
                            "isbn" : self.isbn,
                            "price" : self.price
                        }
                    ]
                with open("books.json","w") as file:
                    json.dump(books_info,file)
                
                print("Changes saved successfully")
            else:
                print("Book not found ")
            
            
    
    def manage_books_copies(self,id,book_id,rack,status):
        copies = [
                {
                    "id":self.id,
                    "book_id":self.book_id,
                    "rack":self.rack,
                    "status":self.status
                }
        ]
        with open("copy.json","w") as file:
            json.dump(copies,file)
        
    
    

                
            