#employee management system
import json
import os
#create a file
FILE="employees.json"

#load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE,"r") as f:
            return json.load(f)
    return []

#save data
def save_data(data):
    with open(FILE,"w") as f:
        json.dump(data, f,indent=4)

#creating a function for adding employees
def add_employees():
    employees=load_data()
    eid=input("enter employee ID: ")
    if any (e["id"] ==eid for e in employees):
        print("employee with this ID already exists")
        return
    name=input("enter employee name: ")
    age=int(input("enter employee age: "))   
    department=input("enter employee department: ")
    #add employees in employees.json file
    employees.append({
        "id": eid,
        "name": name,
        "age": age,
        "department": department
    })
    save_data(employees)
    print("employee added successfully")

#crearing a function for displaying employees
def display_employees():
    employees=load_data()
    for e in employees:
        print(e)

#creating a function for updating employees
def update_employees():
    employees=load_data()
    eid=input("enter employee ID to update: ")
    for e in employees:
        if e["id"]==eid:
            name=input("enter new employee name: ")
            age=int(input("enter new employee age: "))   
            department=input("enter new employee department: ")
            e["name"]=name
            e["age"]=age
            e["department"]=department
            save_data(employees)
            print("employee updated successfully")
            return
    print("employee not found")

#creating a function for deleting employees
def delete_employees():
    employees=load_data()
    eid=input("enter employee ID to delete: ")
    for e in employees:
        if e["id"]==eid:
            employees.remove(e)
            save_data(employees)
            print("employee deleted successfully")
            return
    print("employee not found")

#creating a function for searching employees
def search_employees():
    employees=load_data()
    eid=input("enter employee ID to search: ")
    for e in employees:
        if e["id"]==eid:
            print(e)
            return
    print("employee not found")

#cased base app
while True:
    print("===============================")
    print("=========employee management system=========")
    print("================================")

    print("press 1: add employee")
    print("press 2: view employee")
    print("press 3: update employee")
    print("press 4: delete employee")
    print("press 5: search employee")
    print("press 6: exit")

    choice=input("enter your choice: ")
    if choice=="1":
        add_employees()
    elif choice=="2":
        display_employees()
    elif choice=="3":
        update_employees()
    elif choice=="4":
        delete_employees()
    elif choice=="5":
        search_employees()
    elif choice=="6":
        print("exiting the program")
        break
    else:
        print("invalid choice")
