tasks = input("Enter your tasks for today separated by commas: ").split(",")
done_tasks = []
ongoing_tasks = []
for task in tasks:
    print(f"\n {task} \n")
    complete = input(f"Did you finish {task} already?\n").lower()
    if complete == "yes":
        done_tasks.append(task)
        print("Nice job!")
    else:
        print("Try not to put it off")
        ongoing_tasks.append(task)
    print("-------")
choose = input("Do you want to see your today's progress? (yes/no)\n ").lower()
if choose == "yes":
    print(f"""
             ********Done Tasks********
    {done_tasks}
             ********Ongoing Tasks********
    {ongoing_tasks}
             """)
else:
    input("Please hit enter to exit")