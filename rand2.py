import random
print("Welcome to the Coin Guessing Game!\nChoose a method to toss the coin:")
user_choice=input("1.Using random.random()\n2.Using random.randint()\nEnter your choice(1 or 2) ")
if user_choice=="1":
    random_num=random.random()
    if random_num>=0.5:
        computer_result ="Tails"
    else:
        computer_result ="Heads"
    user_guess=input("Enter your Guess (Heads or Tails): ").lower()
    if user_guess==computer_result.lower():
        print("Congrats! You won!")
    else:
        print(f"Sorry, you lost!\nThe computer is coin toss result was: {computer_result}")

elif user_choice=="2":
    random_num=random.randint(0,1)
    if random_num==0:
        computer_result ="Heads"
    else:
        computer_result ="Tails"
    user_guess=input("Enter your Guess (Heads or Tails): ").lower()
    if user_guess==computer_result.lower():
        print(f"Congratulations! You won!\nThe computer is coin toss result was: {computer_result}")
    else:
        print(f"Sorry, you lost!\nThe computer is coin toss result was: {computer_result}")
else:
    print("Invalid choice. Please select either 1 or 2.")
    