import random

letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]
string_numbers = [str(i) for i in range(10)]
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+', '@']

print("Welcome to the Password Generator!")
no_of_letters = int(input(" how many letters would you like in your password?\n"))
no_of_symbols = int(input(" how many symbols would you like in your password?\n"))
no_of_numbers = int(input(" how many numbers would you like in your password?\n"))

# Easy
# password = ""
# for char in range(0,no_of_letters):
#     password += random.choice(letters)
# for char in range(0,no_of_symbols):
#     password += random.choice(symbols)
# for char in range(0,no_of_numbers):
#     password += random.choice(string_numbers)
#
# print(f"Your password is: {password}")

# Hard
password_list = []
for char in range(0,no_of_letters):
    password_list.append(random.choice(letters))
for char in range(0,no_of_symbols):
    password_list.append(random.choice(symbols))
for char in range(0,no_of_numbers):
    password_list.append(random.choice(string_numbers))
random.shuffle(password_list)
password = "".join(password_list)
# password = ""
# for char in password_list:
#     password += char
print(f"Your password is: {password}")