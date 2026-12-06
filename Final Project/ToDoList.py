# Hayden Fillmore

    # This program is the To-Do list for the second part of the final.
    # Didn't have time to write comments before the deadline since I had to pivot from the poker idea last second :P
    # The program should be able to create the file when run, meaning it works even without the original file.

# ==========

def ToDo():
    FileName = "Final Project/ToDoList.txt"
    Tasks = []

    try:
        with open(FileName, "r") as File:
            Tasks = [Line.strip() for Line in File if Line.strip()]
    except FileNotFoundError:
        with open(FileName, "w") as File:
            pass

    while True:
        print("\n--==<{ TO-DO LIST }>==--")
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Quit")

        Choice = input("\nChoose an option (1, 2, 3, 4):\n> ")

        if Choice == "1":
            if not Tasks:
                print(f"\n{"=" * 25}\nYour to-do list is empty.\n{"=" * 25}")
            else:
                print("\nYour tasks:")
                for i, Task in enumerate(sorted(Tasks), 1):
                    print(f"{i}. {Task}")

        elif Choice == "2":
            Task = input("\nEnter a task to add: ").strip()

            if Task:
                Tasks.append(Task)
                print("\n===========\nTask added!\n===========")
                
                with open(FileName, "w") as File:
                    for Item in Tasks:
                        File.write(Item + "\n")
            else:
                print("\n--==<{ Task cannot be empty! }>==--")

        elif Choice == "3":
            if not Tasks:
                print("\n--==<{ Task list is empty! }>==--")
            else:
                print("\nYour tasks:")
                for i, Task in enumerate(sorted(Tasks), 1):
                    print(f"{i}. {Task}")

                try:
                    number = int(input("\nWhat task will you remove?\n> "))
                    SortedTasks = sorted(Tasks)

                    if 1 <= number <= len(SortedTasks):
                        Removed = SortedTasks[number - 1]
                        Tasks.remove(Removed)
                        print(f"\nRemoved: {Removed}")

                        with open(FileName, "w") as File:
                            for Item in Tasks:
                                File.write(Item + "\n")
                    else:
                        print("\n--==<{ Invalid input! }>==--")
                except ValueError:
                    print("\n--==<{ Invalid input! }>==--")

        elif Choice == "4":
            with open(FileName, "w") as File:
                for Item in Tasks:
                    File.write(Item + "\n")

            print(f"\n{"=" * 27}\nYour tasks have been saved!\n{"=" * 27}")
            break

        else:
            print("\n--==<{ Invalid choice! }>==--")


ToDo()