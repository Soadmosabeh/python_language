print("\nWelcome to the Rock, Paper, Scissors game:")
choice = input("Press Enter to continue or type (Help) for the rules ").capitalize()
if choice == "Help":
    print("""
             *********RULES*********
            1) You choose and the computer chooses
            2) Rock smashes Scissors -> Rock wins 
            3) Scissors cut Paper -> Scissors wins
            4) Paper covers Rock -> Paper wins
    """)
else:
    print("Let's play the game")
choice=input("Enter your choice (rock, paper, scissors): ").lower()
if choice not in ["rock", "paper", "scissors"]:
    print("Invalid choice. Please run the program again and choose rock, paper or scissors.")
else:
    print("\nYou chose: ")
if choice == "rock":
    print("""
    _____
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
elif choice == "paper":
    print("""
    _____
---'   ___)___
          ______)
          _______)
         _______)
---.__________)
""")
else:
    print("""
    _____
---'   ___)___
          ______)
       __________)
      (____)
---.__(___)

""")
import random
print("Computer chose: ")
random_choice = random.choice(["rock", "paper", "scissors"])
if random_choice=="rock":
    print("""
        _____
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
elif random_choice=="paper":
    print("""
    _____
---'   ___)___
          ______)
          _______)
         _______)
---.__________)
""")
else:
    print("""
    _____
---'   ___)___
          ______)
       __________)
      (____)
---.__(___)
""")
if choice == "rock" and random_choice == "scissors":
    print("You win! Rock smashes Scissors")
elif choice == "scissors" and random_choice == "rock":
    print("You lose! Rock smashes Scissors")
elif choice == "paper" and random_choice == "scissors":
    print("You lose! Scissors cut Paper")
elif choice == "scissors" and random_choice == "paper":
    print("You win! Scissors cut Paper")
elif choice == "rock" and random_choice == "paper":
    print("You lose! Paper covers Rock")
elif choice == "paper" and random_choice == "rock":
    print("You win! Paper covers Rock")
else:
    print("Oh no! It's a tie! You both chose the same.")