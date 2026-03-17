from functions import *


print("\nTo-Do-Program 0.1.0\n")
while True:
    menu()
    command = input("Enter command (1-5): ")

    if command == "1":
        add_task()

    elif command == "2":
        view_tasks()

    elif command == "3":
        mark_done()

    elif command == "4":
        delete_task()

    elif command == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid command. Please enter a number between 1 and 5.")
