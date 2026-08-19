names = input("Enter the names of attendees separated by commas: ").split(",")
for person in names:
    print(f"\n{person}\n")
    attending = input("Is this person attending? (yes/no): ").lower()
    if attending == "yes":
        print("Attendance confirmed!")
    else:
        print("Attendance not confirmed.")
    print("----------")
