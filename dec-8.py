# print("=========Text Formator=========")

# # Inputs for users 
# name = input("Enter Your Name: ")
# feedback = input("Enter Your Feedback: ")

# # Remove Extra Spaces between or around of the text 
# clean_name = name.strip()
# clean_feed = feedback.strip()

# # Dashboard
# print("\n---------Dashboard-----------")

# print("Original Name :", name)
# print("Uppercase Name : ", clean_name.upper())
# print("Lowercase Name : ", clean_name.lower())
# print("Title Name : ", clean_name.title())
# print("Title Caps : ", clean_name.capitalize())

# # -------------------------------------

# print("Original Feedback :", feedback)
# print("Uppercase Feedback : ", clean_feed.upper())
# print("Lowercase Feedback : ", clean_feed.lower())
# print("Title Feedback : ", clean_feed.title())



# name = "Rahul"
# print(name.isalpha())

# age = "23"
# age1 = "123acb"
# age = "25.5"
# age = "-26"
# print(age.isdigit())

# age = "123xyz"
# print(age.isalnum())

# message = "   "
# print(message.isspace())

# name = "ayushmann"
# print(name.islower())
# print(name.isupper())


user_input = input("Enter Anything : ")

if user_input.isalpha():
    print("Only alphabets")
elif user_input.isdigit():
    print("Only numbers")
elif user_input.isalnum():
    print("Alphbets and numbers")
elif user_input.isspace():
    print("Space Found")
else:
    print("Misixup texts")