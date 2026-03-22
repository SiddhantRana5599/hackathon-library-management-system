import json
import datetime
currently_issued_books = 0
overdue = {}
members_who_paid_membership = []
total_fine_collected = 0

class Reports:
    def __init__(self):
        with open(r'"C:\Users\cbec\Desktop\hackathon\Books\books.json"') as              books_json_file:
            books_js = json.load(books_json_file)
    
        with open(r'"C:\Users\cbec\Desktop\hackathon\Books\copy.json"') as copies_json_file:
            copies_js = json.load(copies_json_file)
      
        with open(r'"C:\Users\cbec\Desktop\hackathon\Members\members.json"') as members_json_file:
            members_js = json.load(members_json_file)

        with open(r'""C:\Users\cbec\Desktop\hackathon\Issue\issue.json""') as issue_json_file:
            issue_js = json.load(issue_json_file)

        with open(r'""C:\Users\cbec\Desktop\hackathon\Payment\payment.json""') as payment_json_file:
            payment_js = json.load(payment_json_file)
        
        self.menu()
        
        
        
    def menu(self):
        choice = input(''' 
                       1. Currently issued books
                       2. overdue books
                       3. members_who_paid_membership
                       4.total_fine_collected
                       Press anything to exit
                       ''')    

        if choice == '1':
            self.currently_issued_books
        elif choice == '2':
            self.overdue
        elif choice == '3':
            self.members_who_paid_membership
        elif choice == '4':
            self.total_fine_collected
        else:
            exit
    
    
    def currently_issued_books(self,copies_js):
        for key,value in copies_js.items():
            if value.get('status') is True:
                currently_issued_books +=1
        return f' Number of currently issued books = ' ,currently_issued_books
    


    def overdue(self,issue_js):
        for key,value in issue_js.items():
            if value.get('return_duedate') > datetime.date.today():
                overdue.append(issue_js[id])                            
        return f' List of overdue books = ' ,self.overdue
    

    def members_who_paid_membership(self,members_js):
        for key,value in members_js.items():
            if value.get('paid_status') is True:
                members_who_paid_membership.append(members_js[id])                            
        return f' List of Members who paid membership fees = ' ,self.members_who_paid_membership
    
    
    def total_fine_collected(self,issue_js):
        for key,value in issue_js.items():
            total_fine_collected += value.get('fine_amount')
        return f' Total fine collected = ',total_fine_collected
    