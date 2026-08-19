#class_a = ["Ahmed", "Moneer", "Sami", "Fadi"]
#class_b = ["Hala", "Soad", "Marah", "Rana"]
#class_c = class_a + class_b
#print(class_c)
#print(type(class_c))
Library =[]
Wishlist =[]
own_book = input("Enter the name of a book you own: ")
Library.append(own_book)
own_book = input("Enter the name of another book you own (or press 'Enter' to skip): ")
if own_book:
    Library.append(own_book)
print(f"Your library: {Library}")
wish_book = input("Enter the name of a book you wish to have in the future: ")
Wishlist.append(wish_book)
wish_book = input("Enter the name of another book you wish to have (or press 'Enter' to skip): ")
if wish_book:
    Wishlist.append(wish_book)
print(f"Your Wishlist: {Wishlist}")
acquired_book = input("Enter the name of a book from your wishlist that you have acquired (or press 'Enter' to skip): ")
if acquired_book in Wishlist:
    Wishlist.remove(acquired_book)
    Library.append(acquired_book)
print(f"Updated library: {Library}")
print(f"Updated Wishlist: {Wishlist}")
donate_book = input("Enter the name of a book from your library you wish to donate (or press 'Enter' to skip): ")
if donate_book in Library:
    Library.remove(donate_book)
print("\nFinal library after Donations:", Library)