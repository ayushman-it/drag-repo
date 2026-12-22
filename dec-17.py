# data = ["Python", "Chatgpt", "Gemini"]
# # Krish = Join
# print(",".join(data))


# data = "387238278, 3434334343, 443443434"
# result = data.split(",")

# print(type(data))
# print(type(result))

# Krish = Split

# email = "ayushmann@gmail.com"

# print(email.startswith('ayushmann'))
# print(email.endswith('@gmail.com'))


# name = "ayushman"

# num = "3982938"

# mix = "8787Ansh"

# print(name.isalpha())
# print(num.isdigit())
# print(num.isalnum())

# "Ayushman Chourasiya " # Title
# "Ayushman chourasiya " # Cap
# "AYUSHMAN " # Up
# "ayushman" # Low


# mobile = input("Enter Your Phone Number : ")

# if mobile.isdigit() and len(mobile) == 10:
#     print("Valid Number")
# else:
#     print("Not Valid")


# name = 'Mr. Ayushman'
# file = "tcmonedata.pdf"

# print(name.removeprefix("Mr. "))
# print(file.removesuffix(".pdf"))

# text = "Python"

# print(text.find("k"))
# # print(text.index("k"))
# print(text[0:3])
# print(text[-3:])

data = "Python, Chatgpt, Gemini"
new_data = data.split(",")

for index, ele in enumerate(new_data, start=1):
    print(index, ele.strip())
    