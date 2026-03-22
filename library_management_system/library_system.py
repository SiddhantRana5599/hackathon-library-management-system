import json
from Books.books import Book


librarien_no=0
class Library:
    def __init__(self):
        self.menu()
        
        
    def menu(self):
        choice = input(''' 
                   Press 1. login
                   Press 2. Add librarien
                   Press Anything to Exit    
                       ''')
        
        if choice == '1':
            name = input("Enter librarien name ")
            password= input("Enter password ")
            self.library_login(name,password)
            
        elif choice == '2':
            id = librarien_no + 1
            name = input("Enter librarien name ")
            password= input("Enter password ")
            re_password= input("Enter re_password ")
            self.add_librarien(id,name,password,re_password)
            
        else:
            exit
            
            
    def library_login(self,name,password):
        with open("library.json","r") as file:
            login_details = json.load(file)
            if self.name in login_details.get('name') and self.password in login_details.get('password'):
                print("Login successful")
                self.Book =Book()
                
            else:
                print("login failed")            
                
    
    def add_librarien(self,id,name,password,re_password):
        if password==re_password:
            librarien_info = [
                            {
                                "id": librarien_no,
                                "name":self.name,
                                "password" : self.password
                            }
                        ]
            with open("library.json","w") as file:
                json.dump(librarien_info,file)
        
        
        librarian_id = int(input("Enter librarian id "))
        password = int(input("Enter your password "))
        self.library_login()
    
    
library = Library()
print(library)