import json

# with open("tcmone.txt", "a") as file:
#     file.write("Ayushman Chourasiya")

name = input("Enter your name : ")

with open("tcmone.txt", "a") as file:
    file.write(name + "\n")

with open("tcmone.txt", "r") as file:
    data = file.read()

print(data)

# student = [
#     {
#         "id": 1,
#         "name": "Ayushman",
#         "marks": 85
#     },
#     {
#         "id": 2,
#         "name": "Ansh",
#         "marks": 85
#     },
#     {
#         "id": 3,
#         "name": "Mohit",
#         "marks": 85
#     }
# ]

# with open("students.json", "w") as file:
#     json.dump(student, file, indent=4)

# with open("students.json", "r") as file:
#     data = json.load(file)

# new_student = {
#     "id": 4,
#     "name": "Rahul",
#     "marks": 80
# }

# data.append(new_student)

# for st in data:
#     if st["id"] == 2:
#         st["name"] = "Rajesh"
#         break

# for st in data:
#     if st["id"] == 3:
#         data.remove(st)

# with open("students.json", "w") as file:
#     json.dump(data, file, indent=4)


# print("File Created Sucessfully")
# print(data)