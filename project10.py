import string
import random
print("Welcome to the Password Generator")
password =int(input("Enter the total number of characters in the password:"))
pass_letters =int(input("Enter the number of letters in the password:"))
pass_num =int(input("Enter the number of numbers in the password:"))
pass_symbols =int(input("Enter the number of symbols in the password:"))
if password != (pass_letters + pass_num + pass_symbols):
    print("Invalid input: Invalid input. The sum of letters, numbers and symbols does not match the password length.")
else:
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    password_chars = (
        random.choices(letters, k=pass_letters) +
        random.choices(numbers, k=pass_num) +
        random.choices(symbols, k=pass_symbols)
    )
    random.shuffle(password_chars)
    password = "".join(password_chars)
    print("Generated password:", password)