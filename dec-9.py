print("TCMOne")
print("TCMOne")
print("TCMOne")
print("TCMOne")
print("TCMOne")
print("TCMOne")
print("TCMOne")
print("TCMOne")
print("TCMOne")

print("======For In range(End Range)=========")

for i in range(5):
    print(i , "TCMOne")

print("======For In range(Start & End Range)=========")

for i in range(1, 5):
    print(i , "TCMOne")

print("======For In =========")
# =====================LIST=========
# ============0========1=======2======3========4=====
students = ["Aman", "Ankit", "Raj", "Mohan", "Rajesh", "Manshi", "Krish", "Ayushman"]
print("=====Manual=====")

print(students[0])
print(students[1])
print(students[2])
print(students[3])

print("=====By Loop=====")

for i in students:
    print(i)


print("======For In range(Start, End & Step (ADD))=========")
# ------------|--------|
# ----------Start--Stop--Step----------
for i in range(12, 121, 12):
    # 12 + 12 + 12 + 12 + 12...120
    print(i)

print("======While Loop=========")

count = 1
while count <= 5:
    print(count)
    count += 1

print("======Nested Loop=========")

for i in range(1, 4):
    # 1, 2, 3 (3 Times)
    for n in range(1, 4):
        # 1, 2, 3 (3 Times)
        print(i, n)

print("======Nested Loop with Pattern=========")

for i in range(1, 6):
    for s in range(i):
        print("*", end=" ")
    print(" ")

# Project Password Checker

default_pass = "Ayushman111"

for i in range(3):
    pas = input("Enter Your Pass : ")

    if pas == default_pass:
        print("Login Successful")
        break
    else:
        print("Wrong Pass!")

print("Attempt Finish!")