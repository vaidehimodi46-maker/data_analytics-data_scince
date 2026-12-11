import json
file=open("student.json", "r")
if file.mode == 'r':
    data=json.load(file)
    print(data)
    print("name of student ",data["name"])
