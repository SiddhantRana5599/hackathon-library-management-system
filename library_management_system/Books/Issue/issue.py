import json
import datetime

number_issued = 0

class Issue:
    def __init__(self):
        
        with open(r'"C:\Users\cbec\Desktop\hackathon\Members\members.json"') as members_json_file:
            members_js = json.load(members_json_file)
        
        with open(r'"C:\Users\cbec\Desktop\hackathon\Books\copy.json"') as copies_json_file:
            copies_js = json.load(copies_json_file)
        
            
        self.check_member()
        
    def check_member(self,members_js,):
        user_id = input("Enter your membership id ")
        if user_id in members_js.get('member_id') and members_js.get('paid_status') is True:
            print("Welcome to your Library")
            self.assign_copy()
        else:
            print("Login failed, Please register first or kindly update your membership")
    
    def assign_copy(self,copies_js):
        user_book_id = input("Enter the book id ")
        if user_book_id in copies_js.get('book_id'):
            if copies_js.get('status') is True:
                number_issued += 1
                id = number_issued
                copy_id = int(input("Enter copy id "))
                member_id = int(input("Enter member id "))
                issue_date= datetime.date.today()
                return_duedate= datetime.date.today() + datetime.timedelta(days=7)
                return_date=  'NA'
                fine_amount = 0
                
                self.store_issue_info(id,copy_id,member_id,issue_date,return_duedate,return_date,fine_amount)

                copies_js[copy_id]['status'] = False
                
                print("Book assigned successfully")
                
            else:
                print("Book is not currently available. Kindly visit again")
                
        else:
            print("Invalid book id") 
            
            
            
    def store_issue_info(self,id,copy_id,member_id,issue_date,return_duedate,return_date,fine_amount):
                    
                
        issue_info = [
                        {
                            "id": self.id,
                            "copy_id": self.copy_id,
                            "member_id":self.member_id,
                            "issue_date":self.issue_date,
                            "return_duedate" : self.return_duedate,
                            "return_date" : self.return_date,
                            "fine_amount" : self.fine_amount
                        }
                    ]
        with open("issue.json","w") as file:
            json.dump(issue_info,file)