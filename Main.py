from real import Management
man=Management()
while True:
    print("1. List Employees")
    print("2. List Owners")
    print("3. Add Employee")
    print("4. Add Manager")
    print("5. Change Manager")
    print("6. Remove Employee")
    print("7. Remove Manager")
    print("8. Add Owner")
    print("9. Remove Owner")
    print("10. Add Property")
    print("11.Remove Property")
    print("12. Exit")
    choice= int(input("Enter your choice: "))
    if choice==1:
        man.list_employee()
        
    elif choice==2:
        man.owner_list()
    elif choice==3:
        emp_name=input("Enter the Employee name: ") 
        office_id= int(input("Enter the office_id: "))
        man.add_emp(emp_name, office_id)
    elif choice==4:
        emp_name= input("Enter the Employee name: ") 
        office_id=int(input("Enter the office_id: "))
        man.add_manager(emp_name, office_id)
    
    elif choice==5:
        manager_id=int(input("Enter the Manager ID: "))
        office_id=int( input("Enter the office_id: "))
        man.change_manager(manager_id, office_id)
    
    elif choice==6:
        emp_id=int(input("Enter Employee ID: "))
        man.remove_emp(emp_id)
    
    elif choice==7:
        emp_id=int(input("Enter Employee ID: "))
        man.remove_manager(emp_id)
    elif choice==8:
        owner_name= input("Enter Owner Name: ")
        prop_id= int(input("Enter Property ID: "))
        man.add_owner(owner_name, prop_id)
    elif choice==9:
        owner_id=int(input("Enter the Owner ID: "))
        man.remove_owner(owner_id)
    elif choice==10:
        address=input("Enter Address: ")
        city=input("Enter City: ")
        state= input("Enter State: ")
        zip= input("Enter zip: ")
        office_id= int(input("Enter office ID: "))
        man.add_property(address, city, state, zip, office_id)
    
    elif choice==11:
        prop_id= int(input("Enter the Property ID: "))
        man.remove_property(prop_id)
    elif choice==12:
        man.exit()
        break