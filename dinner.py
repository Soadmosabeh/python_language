print("Welcome to 'whose wallet?'\nYou will give me a list of names, and I will pick a person to pay")
names =input("If you are ready, enter the names separated by a comma ").split(", ")
import random
print("\nPlease ask", random.choice(names), "to take her wallet out. Dinner is on her." )