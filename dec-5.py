# Student Grade Management System

# def calc_grade(marks):
#     #  56 | 45
#     if marks >= 0:
#         if marks >= 90:
#             return "A+ Grade"
#         elif marks >= 80:
#             return "A Grade"
#         elif marks >= 70:
#             return "B Grade"
#         elif marks >= 60:
#             return "C Grade"
#         elif marks >= 40:
#             return "Pass"
#         else:
#             return "Fail"
        
#     else:
#         return "Invalid Marks"

# std_name = input("Enter Your Name : ")
# std_marks = int(input("Enter You Marks : "))

# grade = calc_grade(std_marks)

# print(std_name)
# print(grade)


# Python Operators 

# 1. Arthmetic Operator 
# + , -, *, /, //, %, **

# a = 20
# b = 6
# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a // b)
# print(a % b)
# print(a ** b)

# Assignment Operators
# =, +=, -=, *=, /=, **=

# x = 10
# num = 10
# num += 5
# num -= 1
# num *= 2
# num /= 4
# num **= 2
# print(num)

# Comperison Operators
# a = 10
# b = 60

# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)
# print(a != b)

# Logical Operator 
# and, or, not

# Q1. 
# and
# Q2.
# _______

age = 22
salary = 30000

if age >= 18 and salary >= 25000:
    print("Eligible Trip")
else:
    print("Not Eligible Trip")
# Q1.
# or
# Q2.

day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")
else: 
    print("Working Day")

is_sunday = True

if not is_sunday:
    print("Saturday")
else: 
    print("Sunday")