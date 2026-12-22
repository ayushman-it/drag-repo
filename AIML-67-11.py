# Data Type
# 1. Premitive
# name = "Ayushman" #String
# age = 34 #Ini
# is_eligible = True #Boolean
# result = 80.56 #Float

# 2. Non Premitive
# group1 = [12, 13, 15, 16, 12, 13, 18] #List
# print("====List [12, 13, 15, 16, 12, 13, 18]=====")
# print(group1)
# print(group1[3])
# print("=========")

# group2 = (12, 13, 15, 16, 12, 13, 18) #Tuple
# print("====Tuple [12, 13, 15, 16, 12, 13, 18]=====")
# print(group2)
# print(group2[3])
# print("=========")

# group3 = {12, 13, 15, 16, 12, 13, 18} #Set
# print("====Set [12, 13, 15, 16, 12, 13, 18]=====")
# print(group3)
# print(group3[3])
# print("=========")

# # ==========0=========1=========2=============
# fruits = ["Apple", "Mango", "Banana"]

# # Add at the end
# fruits.append("Orange")

# # Add at the specific Index
# fruits.insert(1, "Grapes")

# # Replace by Index
# fruits[0] = "Gouwa"

# # Remove by Value
# fruits.remove("Banana")

# # Remove By Index
# fruits.pop(2)

# # Add Multiple values
# fruits.extend(["kiwi", "Papaya", "Tomato"])

# # Clear all
# fruits.clear()

# print(fruits)

# Set
# fruits = {"Apple", "Mango", "Banana"}
# List = Update, Add , Remove , Replace, Clear
# Tuple = Add, remove
# Set = Add, Update, remove, 

# Add a value
# fruits.add("Orange")

# # Remove
# fruits.remove("Apple")

# # Replacement Flow 
# fruits.discard("Banana")
# fruits.add("Pineapple")

# # Pop Arbitory Values
# fruits.pop()

# #Clear
# fruits.clear()

# print(fruits)


fruits = ("Apple", "Mango", "Banana")
print(fruits)

# Convert Tupple -----> List

data = list(fruits)

data.append("Grapes")
data[2] = "Pineapple"

data.remove("Mango")

fruist = tuple(data)

print(fruist)














