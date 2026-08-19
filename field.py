print("Welcome to place the rabbit")
field =[["🌿","🌿","🌿"],["🌿","🌿","🌿"],["🌿","🌿","🌿"]]
print(f"\n{field[0]}\n{field[1]}\n{field[2]}\n")
print("Where should the rabbit go?🐇")
choicer = input("Plaese choose a row and a cloumn ")
row = int(choicer[0]) - 1
cloumn = int(choicer[1]) - 1
field[row][cloumn] = "🐇"
print("\nSuccess.... ")
print(f"\n{field[0]}\n{field[1]}\n{field[2]}\n")