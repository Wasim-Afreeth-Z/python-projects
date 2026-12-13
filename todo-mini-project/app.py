"Basic TODO app:"

import tasks


def main():
    print("Welcome to the TODO App")

    while True:
        tasks.show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            tasks.add_task()
        elif choice == "2":
            tasks.view_tasks()
        elif choice == "3":
            tasks.update_task()
        elif choice == "4":
            tasks.delete_task()
        elif choice == "5":
            tasks.toggle_status()
        elif choice == "6":
            tasks.search_tasks()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1-7.")
        print()


if __name__ == "__main__":
    main()
