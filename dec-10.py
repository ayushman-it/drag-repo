# Default Parameter
# def greet(name, course="Python"):
#     print("Welcome: ", name)
#     print("Course: ", course)

# greet("Krish")
# greet("Ansh", "AI/ML")


# Discount Calculator

# def calculator(price, additional_disc, discount=10):
#     amnt = price * discount / 100
#     addi = amnt * additional_disc / 100
#     return "Discounted Price is ", price - amnt - addi  ,"You saved your ", amnt, "And Additional Discount is ", addi

# print(calculator(300, 10))
# print(calculator(250, 0))

# def mixup(orange, apple):
#     print("Fruit 1 : ", orange, " | Fruit 2 ", apple)

# mixup("Orange", "Apple")

# def employee(name, age, salary):
#     print("Name : ", name)
#     print("Age : ", age)
#     print("Salary : ", salary)

# employee(
#     71287,
#     "Ayushman",
#     24
# )

# print("========================")
# # Keyword Arguement
# employee(
#     salary=71287,
#     name="Ayushman",
#     age=24
# )

# Global Variable
# namee = "I am Test"

# def test():
#     # Local Variable
#     print(namee)

# test()

# print(namee)


balance = 5000

def deposit():
    # Global Variable
    global balancia

    balancia = balance + 1000

deposit()

print(balancia)