# range(stop)
# range(start, stop)
# range(start, stop, step)
print("\n ****Welcome to the multiplication table****")
num1 = int(input("Enter a number: "))
print(f"\nMultiplication table for {num1}\n")
for i in range(1, 11):
    print(f"{num1} x {i} = {num1*i}")