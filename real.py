import mysql.connector
from owner import Owner
from employee import Employee
class Management:
    def __init__(self):
        self.conn= mysql.connector.connect(
            host="127.0.0.1",
            user="root" ,
            password="12345678",
            database="Estate"
            )
        self.cursor= self.conn.cursor()
        
    def add_emp(self,emp_name,office_id):
        self.cursor.execute(
            """
            insert into Employee (emp_name,office_id) values(%s,%s)
            """,(emp_name,office_id)
            )
        self.conn.commit()
        print("Employee added successfully")
    def add_manager(self,emp_name,office_id):
        self.cursor.execute(
            """
            insert into Employee (emp_name,office_id) values(%s,%s)
            """,(emp_name,office_id)
            )
        manager_id= self.cursor.lastrowid
        self.cursor.execute(
            """
            insert into SalesOffice(manager_id) values(%s)
            """,(manager_id,)
            )
        self.conn.commit()
        print("Manager added successfully")
    def change_manager(self,manager_id,office_id):
        self.cursor.execute(
            """
            update SalesOffice
            set manager_id=%s
            where office_id=%s
            """,(manager_id,office_id)
            )
        self.conn.commit()
        print("Manager changed successfully")
    def remove_emp(self,emp_id):
        self.cursor.execute(
            """
            delete from Employee where emp_id=%s
            """, (emp_id,)
            )
        self.conn.commit()
        print("Employee removed successfully")
    def remove_manager(self,emp_id):
        self.cursor.execute(
            """
            Delete from SalesOffice where manager_id=%s
            """, (emp_id,)
            )
        self.cursor.execute(
            """
            Delete from Employee where emp_id=%s
            """, (emp_id,)
            )
        self.conn.commit()
        print("Manager removed successfully")
    def add_owner(self,owner_name,prop_id):
        self.cursor.execute(
            """
            insert into Owner(owner_name) values(%s)
            """,(owner_name,)
            )
        owner_id= self.cursor.lastrowid
        self.cursor.execute(
            """
            insert into PropertyOwner(owner_id,prop_id) values(%s,%s)
            """,(owner_id,prop_id)
            )
        self.conn.commit()
        print("Owner added successfully")
    def remove_owner(self,owner_id):
        self.cursor.execute(
            """
            delete from PropertyOwner where owner_id=%s
            """,(owner_id,)
            )
        self.cursor.execute(
            """
            delete from Owner where owner_id=%s
            """,(owner_id,)
            )
        self.conn.commit()
        print("Owner removed successfully")
        
    def add_property(self,address, city, state,zip, office_id):
        self.cursor.execute(
            """
            insert into Propert (address, city, state,zip, office_id) values(%s,%s,%s,%s,%s)
            """,(address, city, state,zip, office_id)
            )
        self.conn.commit()
        print("Property added successfully")
    def remove_property(self,prop_id):
        self.cursor.execute(
            """
            delete from PropertyOwner where prop_id=%s
            """,(prop_id,)
            )
        
        self.cursor.execute(
            """
            delete from Property where prop_id=%s
            """,(prop_id,)
            )
        self.conn.commit()
        print("Property removed Successfully")
    def list_employee(self):
        self.cursor.execute(
            """
            select * from Employee
            """
            )
        employees= self.cursor.fetchall()
        if not employees:
            print("There is no employees added")
        else:
            print("\n Current Employees:")
            for emp_id,emp_name,office_id in employees:
                emp=Employee(emp_id, emp_name, office_id)
                print(emp.get_details())
    def owner_list(self):
        self.cursor.execute(
            """
            select o.owner_id,o.owner_name,p.prop_id
            from Owner o
            join PropertyOwner p on o.owner_id=p.owner_id
            """
            )
        owners= self.cursor.fetchall()
        print("\n Current Property Owners")
        for owner_id,owner_name,prop_id in owners:
            ow=Owner(owner_id,owner_name,prop_id)
            print(ow.details())
    def exit(self):
        self.cursor.close()
        self.conn.close()
        print("Connection closed")