attendees = ["Bob", "David", "Eve"]
for person in attendees:
    print(person)
    attending = input("Is this person attending? (yes/no): ").lower()
    if attending == "yes":
        print("Attendance confirmed!")
    else:
        print("Attendance not confirmed.")
    print("----------")