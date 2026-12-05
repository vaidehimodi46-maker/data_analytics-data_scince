import json
import os
#create a file
FILE="students.json"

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


#creating a function for adding students

def add_students():
    students=load_data()
    sid=input("enter student ID: ")
    if any (s["id"] ==sid for s in students):
        print("student with this ID already exists")
        return
    name=input("enter student name: ")
    age=int(input("enter student age: "))   
    grade=input("enter student grade: ")
    #add students in students.json file
    students.append({
        "id": sid,
        "name": name,
        "age": age,
        "grade": grade
    })
    save_data(students)
    print("student added successfully") 

#creating a function for displaying students
def display_students():
    students=load_data()
    for s in students:
        print(s)

#creating a function for updating students
def update_students():
    students=load_data()
    sid=input("enter student ID to update: ")
    for s in students:
        if s["id"]==sid:
            name=input("enter new student name: ")
            age=int(input("enter new student age: "))   
            grade=input("enter new student grade: ")
            s["name"]=name
            s["age"]=age
            s["grade"]=grade
            save_data(students)
            print("student updated successfully")
            return
    print("student not found")

#creating a function for deleting students
def delete_students():
    students=load_data()
    sid=input("enter student ID to delete: ")
    for s in students:
        if s["id"]==sid:
            students.remove(s)
            save_data(students)
            print("student deleted successfully")
            return
    print("student not found")

#creating a function for searching students
def search_students():
    students=load_data()
    sid=input("enter student ID to search")
    for s in students:
        if s["id"]==sid:
            print(s)
            return
    print("student not found")



#case based app
while True:
    print("===============================")
    print("=========student management system=========")
    print("================================")

    print("press 1: add student")
    print("press 2: view student")
    print("press 3: update student")
    print("press 4: delete student")
    print("press 5: search student")
    print("press 6: exit")

    choice=input("enter your choice: ")
    if choice=="1":
        add_students()
    elif choice=="2":
        display_students()
    elif choice=="3":
        update_students()
    elif choice=="4":
        delete_students()
    elif choice=="5":
        search_students()
    elif choice=="6":
        print("exiting the program")
        break
    else:
        print("invalid choice")

