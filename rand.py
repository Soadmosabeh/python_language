password = int(input("Enter a 4-digit PIN code: "))
import random
password_random =random.randint(1000,9999)
if len(str(password))==4:
    if password==password_random:
        print("Good job!")
    else:
        print(f"Failer! PIN code did not match.\nThe computer generated this PIN: {password_random}")
else:
   print("Please enter 4 digits")