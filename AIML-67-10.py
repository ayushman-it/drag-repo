# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")

# ----------------------------------
# -----------------Loop-----------------------

# for agent in range(25):
#   print("Hello")

# =============Start | End
# for agent in range(1, 26):
#   print(agent)
print("==========Nested Loop========================")
for agent in range(1, 4):
    for num in range(1, 5):
      print(agent, num)

print("==========Grater Then & Less Then========================")
num1 = 50
num2 = 20
print(num1 < num2)


print("==========While Loop==================")
# While Loop
count = 1
# ------1,2,3,4,5
while count <= 5:
  print(count)
  count += 1
  
print("==========Loop with Start, End & Step Way=================")
              #  |----------- |
# ---------------S---E---Step--
for num in range(3, 31, 10):
  print(num)

print("==========String Loop========================")
name = "Python"
for letter in name:
  print(letter)

# -------------0--------1-------2--------3------------
students = ["Rahul", "Aman", "Priya", "Rohan", "Mohan", "Rakesh", "Suresh", "Rajiv", "Ranjit", "Manoj"]

# Manual Way
print("==========Manual Way========================")
print(students[0])
print(students[1])
print(students[2])
print(students[3])
print("==============================++++++++++====")

print("==========Loop Way========================")
for agent in students:
  print(agent)






