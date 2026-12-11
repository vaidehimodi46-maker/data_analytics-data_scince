
import json
import os

# create a file
FILE = "employees.json"

# set password
def set_password():
    if os.path.exists("password.txt"):
        with open("password.txt", "r") as f:
            password = int(f.read())
    else:
        password = 1234
        with open("password.txt", "w") as f:
            f.write(str(password))

    user_password = int(input("Enter password to access the app: "))

    if user_password == password:
        print("Access granted.")
        return True
    else:
        print("Access denied.")
        return False


# load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


# save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# update password
def update_password():
    if os.path.exists("password.txt"):
        with open("password.txt", "r") as f:
            password = int(f.read())
    else:
        password = 1234
        with open("password.txt", "w") as f:
            f.write(str(password))

    user_password = int(input("Enter current password to update: "))

    if user_password == password:
        new_password = int(input("Enter new password: "))

        with open("password.txt", "w") as f:
            f.write(str(new_password))

        print("Password updated successfully.")
    else:
        print("Incorrect current password. Password not updated.")


# add employee
def add_employee():
    employees = load_data()

    eid = int(input("Enter employee ID: "))

    if any(employee["id"] == eid for employee in employees):
        print("This employee ID already exists.")
        return

    name = input("Enter employee name: ")
    age = int(input("Enter employee age: "))
    gender = input("Enter employee gender: ")
    department = input("Enter employee department: ")
    salary = float(input("Enter employee salary: "))
    designation = input("Enter employee designation: ")

    employees.append({
        "id": eid,
        "name": name,
        "age": age,
        "gender": gender,
        "department": department,
        "salary": salary,
        "designation": designation
    })

    save_data(employees)
    print("Employee data added successfully!!!")


# display employees
def display_employees():
    employees = load_data()

    for e in employees:
        print(e)


# search employee
def search_employee():
    employees = load_data()

    eid = int(input("Enter employee ID to search: "))

    for e in employees:
        if e["id"] == eid:
            print(e)
            return

    print("Employee not found.")


# update employee
def update_employee():
    employees = load_data()

    eid = int(input("Enter employee ID to update: "))

    for e in employees:
        if e["id"] == eid:

            name = input("Enter employee name: ")
            age = int(input("Enter employee age: "))
            gender = input("Enter employee gender: ")
            department = input("Enter employee department: ")
            salary = float(input("Enter employee salary: "))
            designation = input("Enter employee designation: ")

            e["name"] = name
            e["age"] = age
            e["gender"] = gender
            e["department"] = department
            e["salary"] = salary
            e["designation"] = designation

            save_data(employees)
            print("Employee data updated successfully!!!")
            return

    print("Employee not found.")


# delete employee
def delete_employee():
    employees = load_data()

    eid = int(input("Enter employee ID to delete: "))

    for e in employees:
        if e["id"] == eid:
            employees.remove(e)
            save_data(employees)
            print("Employee data deleted successfully!!!")
            return

    print("Employee not found.")


# password check
if not set_password():
    exit()


# case-based application
while True:

    print("===============================")
    print("====== EMPLOYEE MANAGEMENT SYSTEM ======")
    print("===============================")

    print("Press 1: Add employee")
    print("Press 2: View employees")
    print("Press 3: Search employee")
    print("Press 4: Update employee")
    print("Press 5: Delete employee")
    print("Press 6: Update password")
    print("Press 7: Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_employee()

    elif choice == 2:
        display_employees()

    elif choice == 3:
        search_employee()

    elif choice == 4:
        update_employee()

    elif choice == 5:
        delete_employee()

    elif choice == 6:
        update_password()

    elif choice == 7:
        print("Thank you for using Employee Management System.")
        break

    else:
        print("Invalid choice. Please try again.")
