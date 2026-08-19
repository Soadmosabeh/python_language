color =[]
fav_color = input("Add the first color you like: ")
color.append(fav_color)
guess=input("Do you want to add more colors? Yes or No? ").lower()
if guess=="yes":
    fav_color=input("Add another color to the list: ")
    color.append(fav_color)
    print(f"The color you like are:\n{color}")
else:
    print(f"The color you like is:\n{color}")