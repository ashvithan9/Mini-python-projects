import random

# simple password manager

letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_',
           '=', '+', '[', ']', '{', '}', ';', ':', '<', '>', '?', '/']

password = ""

# easy way

print("Welcome to password generator\n")

no_letters = int(input("How many letters would you like in your password?\n"))
no_numbers = int(input("How many letters would you like in your password?\n"))
no_symbols = int(input("How many symbols would you like in your password?\n"))

for i in range(0, no_letters):
    letter_pw = random.choice(letters)
    password += letter_pw

for i in range(0, no_numbers):
    number_pw = random.choice(numbers)
    password += number_pw

for i in range(0, no_symbols):
    symbol_pw = random.choice(symbols)
    password += symbol_pw

print("Your password in easy way is: " + password)

pw_list = []

for i in password:
    pw_list.append(i)

for i in range(1, 10):
    random.shuffle(pw_list)

print("Your password in hard way is: " )

for i in pw_list:
    print(i, end="")


