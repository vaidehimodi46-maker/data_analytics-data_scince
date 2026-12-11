#json stand for javascript object notation
#json is in document formate
#json data is used for api calling
#json data is raw data formate

import json
student = {
    "id": 1,
    "name":"vaidehi",
    "age": 20,
    "salary": 25000,
    "department": "IT",
    "skills": ["python", "java", "sql"]
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)
    print("data written to json file successfully")

