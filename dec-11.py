# print("Apple")
# print("Banana")
# print("Grapes")

# JavaScript
# function kuchBhi(){}
# kuchBhi();

# def Apple():
#     print("Apple Is in the house")

# def Banana():
#     print("Banana is in the house")

# def Grapes():
#     print("Grapes is in the house")

# fruit = input("Enter Your Fruit : ")

# if fruit == "apple":
#     # Function Calling...
#     Apple()
# elif fruit == "banana":
#     # Function Calling...
#     Banana()
# elif fruit == "grapes":
#     # Function Calling...
#     Grapes()
# else:
#     print("NOT FOUND")


# def add(x, y):
#     result = x + y
#     print(result)

# add(45, 32)
# add(32, 45)
# add(34, 56)

# def add(x, y):
#     return x + y

# result = add(23, 34)

# print(result)

# def calc(a, b, op):

#     if op == "+":
#         return a + b
#     elif op == "-":
#         return a - b
#     elif op == "*":
#         return a * b
#     elif op == "/":
#         return a / b
#     else:
#         return "Invalid Op"

# print(calc(23, 43, "+"))
# print(calc(23, 43, "-"))
# print(calc(23, 43, "*"))
# print(calc(23, 43, "/"))

# def welc(name="Joy"):
#     print(name)

# welc()

# def welc(name, id="TCMOne-"):
#     fact = id + name
#     print(fact)

# welc("Ayushan")

def check_result(name, marks):
 
    if marks >= 40:
        if marks >= 90:
            result = "A++"
        elif marks >= 75:
            result = "A"
        elif marks >= 65:
            result = "B"
        else:
            result = "C"

        print(name, "Passed", result)
    else:
        print("Fail")

allstd = [
    ("Aman", 95),
    ("Ankita", 80),
    ("Raj", 35),
    ("Ankit", 65),
]

for std in allstd:
    # Initial Variable
    fect_name = std[0]
    fect_marks = std[1]

    check_result(fect_name, fect_marks)

