class Employee:
    def __init__(self,emp_id,emp_name,office_id):
        self.emp_id= emp_id
        self.emp_name= emp_name
        self.office_id= office_id
        
    def get_details(self):
        return f"emp_id: {self.emp_id} , emp_name: {self.emp_name} , office_id: {self.office_id}"