print("\n***** Welcome to iShop calculator *****\n")
items = []
price = []
item_count = int(input("How many items are in your basket today? "))
if item_count > 0:
    for i in range(0, item_count):
        item_name = input(f"Please tell me the name of the item number {i+1}: ")
        items.append(item_name)
        item_price = float(input(f"What is the price of {item_name}?\n$"))
        price.append(item_price)
    choice = input("Would you like to see your entire basket items? (yes/no) ").lower()
    if choice == "yes":
        print(items)
        see_total = input("Would you like to see how much it will cost? (yes/no) ").lower()
        if see_total == "yes":
            print("\nBuying these items will cost:")
            print(sum(price))
    else:
        input("Please hit enter to exit")
else:
    print("Seems like you are not in the mood to shop today. Please come back later.")