import json

class Payment:
    def __init__(self):
        payment_id = int(input("Enter payment id "))
        member_id = int(input("Enter member id "))
        amount= float(input("Enter amount "))
        type = input("Enter type ")
        transaction_time = input("Enter transaction_time ")
        nextpayment_duedate = input("Enter nextpayment_duedate ")
        self.payment(payment_id,member_id,amount,type,transaction_time,nextpayment_duedate)
        
        
        
    def payment(self,payment_id,member_id,amount,type,transaction_time,nextpayment_duedate):
        payment_info = [
                {
                    "payment_id": payment_id,
                    "member_id":member_id,
                    "amount":amount,
                    "type" : type,
                    "transaction_time" : transaction_time,
                    "nextpayment_duedate" : nextpayment_duedate                         
                }
            ]
        with open("payment.json","w") as file:
                json.dump(payment_info,file)
