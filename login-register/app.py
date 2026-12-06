# Simple login and register system

users = {} 


def register(username, password):
    if not username or not password:
        return "Username and password cannot be empty."

    if username in users:
        return "Username already exists. Please choose a different one."

    users[username] = password
    return "Registration successful!"


def login(username, password):
    if username not in users:
        return "User not found. Please register first."

    if users[username] != password:
        return "Incorrect password."

    return "Login successful!"


def reset_password(username, new_password):
    if username not in users:
        return "User not found."
    if not new_password:
        return "Password cannot be empty."

    users[username] = new_password
    return "Password reset successful!"


def login_flow():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    result = login(username, password)
    print(result)

    if result == "Incorrect password.":
        choice = input("Forgot password? (y/n): ").strip().lower()
        if choice == "y":
            new_password = input("Enter new password: ").strip()
            reset_result = reset_password(username, new_password)
            print(reset_result)
            if reset_result == "Password reset successful!":
                print("Please login with your new password.")
                login_username = input("Enter username: ").strip()
                login_password = input("Enter password: ").strip()
                print(login(login_username, login_password))


def main():
    while True:
        print("\n--- Menu ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            username = input("Enter username: ").strip()
            password = input("Enter password: ").strip()
            result = register(username, password)
            print(result)

            if result == "Registration successful!":
                print("\n--- Login ---")
                login_flow()

        elif choice == "2":
            print("\n--- Login ---")
            login_flow()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
