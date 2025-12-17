from database import create_table
from employee import *

create_table()

while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee Salary")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = int(input("ID: "))
        name = input("Name: ")
        email = input("Email: ")
        dept = input("Department: ")
        salary = float(input("Salary: "))
        add_employee(emp_id, name, email, dept, salary)

    elif choice == "2":
        view_employees()

    elif choice == "3":
        emp_id = int(input("Employee ID: "))
        salary = float(input("New Salary: "))
        update_employee(emp_id, salary)

    elif choice == "4":
        emp_id = int(input("Employee ID: "))
        delete_employee(emp_id)

    elif choice == "5":
        print("👋 Exiting...")
        break

    else:
        print("❌ Invalid choice")
