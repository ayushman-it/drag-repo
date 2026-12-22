

# In Build Method

# Maximum
# print(max(marks))

# Minimum
# print(min(marks))

# print(sum(marks))

# print(len(marks))

# Average
# average = sum(marks) / len(marks)

# print(average)

# Round
# price = 99.6689

# print(round(price))
# print(round(price, 2))
# print(round(price, 5))

# Absolute
# print(abs(-500))
# print(abs(500))

# actual = 100
# predicted = 120
# output = abs(actual - predicted) 
# print(output)


# char = ["c", "a", "d", "b", "e", "g", "f", "h" , "i"]

# nums = [4, 2, 3, 1]

# print(sorted(nums))

# print(list(reversed(nums)))

# result = [False, False, False, False]

# marks = [45, 78, 100, 23, 54, 90]

# print(any(agent < 40 for agent in marks))


# student = ["Rahul", "Aman", "Priya"]
# marks = [85, 78, 92]

# for a1, a2 in zip(student, marks):
#     print(a1, " - ", a2)


items = ["Keyboard", "Mouse", "Watch", "Monitor", "PC", "Laptop"]

price = [1200, 4500, 2300, 5600, 800, 3200]

for a1, a2 in zip(items, price):
    print(a1, " - ", a2)
