"""Basic ATM app: handles the menu and user input."""

import calculation


def read_amount(prompt):
    text = input(prompt).strip()
    try:
        return float(text)
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return None


def login():
    account_number = input("Enter your account number: ").strip()

    if calculation.get_account(account_number) is None:
        print("Account not found.")
        return None

    while True:
        pin = input("Enter your 4-digit PIN: ").strip()
        if calculation.check_pin(account_number, pin):
            print(f"Login successful. Welcome, {calculation.get_name(account_number)}!\n")
            return account_number
        print("Wrong PIN. Please try again.")


def show_menu():
    print("===== ATM MENU =====")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


def main():
    print("Welcome to the Python ATM")

    account_number = login()
    if account_number is None:
        return

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            print(f"Your balance is {calculation.get_balance(account_number):.2f}\n")

        elif choice == "2":
            amount = read_amount("Deposit amount: ")
            if amount is not None:
                ok, message = calculation.deposit(account_number, amount)
                print(message + "\n")

        elif choice == "3":
            amount = read_amount("Withdraw amount: ")
            if amount is not None:
                ok, message = calculation.withdraw(account_number, amount)
                print(message + "\n")

        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please pick 1-4.\n")


if __name__ == "__main__":
    main()
