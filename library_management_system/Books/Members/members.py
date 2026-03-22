import json
membership_no = 0
class Member:
    def __init__(self):
        self.menu()
    
    def menu(self):
        choice = input(''' 
                   Press 1. Add Member
                   Press 2. Edit Member
                   Press Anything to Exit    
                       ''')
        
        if choice == '1':
            id = membership_no + 1
            name = input("Enter member name ")
            email= input("Enter member email ")
            phone = input("Enter member phone number ")
            nextpayment_duedate = input("Enter next payment due date ")
            paid_status = bool(input("Enter paid status "))
            self.add_books(id,name,email,phone,nextpayment_duedate,paid_status)
        elif choice == '2':
            member_id = int(input("Enter membership id "))
            self.edit_member_information(member_id)
        
        else:
            exit    
    
    def add_member(self,id,name,email,phone,nextpayment_duedate,paid_status):
        member_info = [
                        {
                            "id": self.id,
                            "name":self.name,
                            "email":self.email,
                            "phone" : self.phone,
                            "nextpayment_duedate" : self.nextpayment_duedate,
                            "payment_status" : self.paid_status
                        }
                    ]
        with open("members.json","w") as file:
            json.dump(member_info,file)
    
    def edit_member_information(self,member_id):
        with open("members.json","r") as file:
            json.load(file)
            if self.member_id in file:
                id = membership_no + 1
                name = input("Enter member name ")
                email= input("Enter member email ")
                phone = input("Enter member phone number ")
                nextpayment_duedate = input("Enter next payment due date ")
                paid_status = bool(input("Enter paid status "))

                member_info = [
                        {
                            "id": self.id,
                            "name":self.name,
                            "email":self.email,
                            "phone" : self.phone,
                            "nextpayment_duedate" : self.nextpayment_duedate,
                            "payment_status" : self.paid_status
                        }
                    ]
                with open("members.json","w") as file:
                    json.dump(member_info,file)
                
                print("Member Information saved successfully")
            else:
                print("Member not found ")
            
            