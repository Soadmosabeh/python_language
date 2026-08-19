basket = [["Apples", "Banans"], ["Milk","Water"]]
print(basket)
choice =input("Press enter to change the content..... ")
basket[0].insert(0, "Oranges")
basket[0].append("Kiwis")
basket[1].insert(0, "Coffee")
basket[1].remove("Water")
basket[1].append("Tea")
basket.append([1, 2, 3])
print(basket)

