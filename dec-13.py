
# # -----------0--------1----------2----
# fruits = ["Apple", "Banana", "Grapes"]

# # Add
# fruits.append("Mango")

# # Insert
# fruits.insert(1, "Orange")

# # Update
# fruits[3] = "Pineapple"


# #Extends
# fruits.extend(["Tomato", "Watermelon"])

# # Remove
# fruits.remove("Tomato")

# # pop
# fruits.pop(2)

# # clear
# # fruits.clear()

# print(fruits)

# =--------------------Set-------------------------------

# fruits = {"Apple", "Banana", "Grapes"}

# # add
# fruits.add("Mango")

# # Update 
# fruits.update(["Kiwi", "Pineapple"])

# # Remove 
# fruits.remove("Banana")

# # Replace Flow
# fruits.discard("Grapes")
# fruits.add("Orange")

# #pop
# fruits.pop()

# # Clear
# fruits.clear()

# print(fruits)

# =--------------------Tuple-------------------------------

# fruits = ("Apple", "Banana", "Grapes")

# # Step - 01
# new_data = list(fruits)

# # Acions
# new_data.append("Mnago")
# new_data[0] = "Pineapple"
# new_data.remove("Grapes")

# # Convert list in to tuple
# fruits = tuple(new_data)

# print(fruits)



# student = {"Rahul", 22, "AI/ML"}

# Dictionary
student = {
    # Key --- Value
    "name": "Rahul",
    "age": 23,
    "course": "AI/ML"
}

# Access
# print(student["name"])

# Add
student["city"] = "Bilaspur"

# Update
student["age"] = 24


fruits =  {"Apple", "Banana", "Grapes"}
price = {10, 20, 30}

# data = dict.fromkeys(fruits, price)

data = dict(zip(fruits, price))

print(data)

# Remove
# student.pop("course")

# Remove
# del student["age"]

# print(student)


# print(student.values())
# print(student.keys())
# print(student.items())
# print(student.get("name"))
# print(student.pop())
