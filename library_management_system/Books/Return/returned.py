import json
import datetime

class Return:
    def __init__(self):
        
        with open(r'""C:\Users\cbec\Desktop\hackathon\Issue\issue.json""') as issue_json_file:
            issue_js = json.load(issue_json_file)
            
        with open(r'"C:\Users\cbec\Desktop\hackathon\Books\copy.json"') as copies_json_file:
            copies_js = json.load(copies_json_file)
            
        copy_id = int(input("Enter copy id "))
        self.return_flow(copy_id,issue_js,copies_js)
        
    
    def return_flow(self,copy_id,issue_js,copies_js):
        for key,value in issue_js.items():
            if copy_id in value.get('copy_id'):
                due_date = value.get('return_duedate')
                return_date = datetime.date.today()
                if return_date <=  due_date:
                    copies_js[copy_id]['status'] = True
                else:
                    delay = return_date - due_date
                    fine = delay * 5
                    issue_js['fine_amount'] = fine
                    
                    copies_js[copy_id]['status'] = True
        return " Book returned successfully"

