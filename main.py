import json

student = {"name": "Daniela", "age": 21, "faculty": "Computer Science"}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r") as file:
    stud = json.load(file)

print(stud["name"])

users = [
    {"id": 1, "name": "Ana", "age": 19},
    {"id": 2, "name": "Ion", "age": 17},
    {"id": 3, "name": "Maria", "age": 22},
]

with open("users.json", "w") as file:
    json.dump(users, file, indent=4)


with open("users.json", "r") as file:
    users = json.load(file)
    for user in users:
        if user["age"] > 18:
            print(user)


def save_user(user):
    with open("users.json", "r") as file:
        users = json.load(file)
    users.append(user)
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)


save_user({"id": 4, "name": "Daniela", "age": 21})
