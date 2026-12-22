
bot = int(input("\n Press 1 for Fruits \n Press 2 for Users \n Press 3 for Products \n Press 4 for Groceries : "))

def add(userValue):
    fruits = ["Apple", "Banana", "Grapes"]
    users = ["Aman", "Rohan", "Ravi", "rajesh"]
    product = ["Keyboard", "Mouse", "Monitor", "CPU"]
    groceries = ["Tomato", "Potato", "Brinjal"]

    if userValue == 1:
        for f in fruits:
            print(f)
    elif userValue == 2:
        for u in users:
            print(u)
    elif userValue == 3:
        for p in product:
            print(p)
    elif userValue == 4:
        for g in groceries:
            print(g)
    else:
        print("invalid action!")

add(bot)

