# Product Price Filter

# Product | Prices | Budget (User)

# fruits = ["Apple", "Banana", "Grapes", "Mango"]
# price = (100, 40, 80, 60)

# data = dict(zip(fruits, price))

# print(data)

# # Input
# budget = int(input("Enter Your Budget : "))

# def filter_data(data, budget):
#     result = {}

#     for pr, price in data.items():
#         if price <= budget:
#            result[pr] = price

#     return result     

# print(filter_data(data, budget))

# student = []
# marks = []

# total = int(input("Enter Total Students : ")) #2

# ---------------2
# for i in range(total):
#     name = input("Enter Student Name : ")
#     score = int(input("Enter Student marks : "))

#     student.append(name)
#     marks.append(score)

# data = dict(zip(student, marks))

# min_std = int(input("Enter min marks : "))

# result = {}

# for n, s in data.items():
#     if s >= min_std:
#         result[n] = s

# print("Filtered Students = ", result)

# def add(a, b):
#     return a + b

# print(add(10, 10))

# add = lambda a, b: a + b

# print(add(10, 29))