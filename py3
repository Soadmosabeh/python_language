age = input("Please enter your age: \n")
license = input("Are you have a license? (YES)or (NO) \n")
if age>="18"and license.lower()=="yes":
    print("You can drive.")
elif age<"18" or license.lower()=="no":
    print("You cannot drive.")
else:
    print(f"Sorry, your entery of [{license}] is not understood.")