"""ATM logic: static accounts and money operations."""

# Static accounts, keyed by account number.
accounts = {
    "1001": {"name": "Alice", "pin": "1234", "balance": 1000.0},
    "1002": {"name": "Bob", "pin": "5678", "balance": 2500.0},
    "1003": {"name": "Charlie", "pin": "9012", "balance": 500.0},
}

MIN_WITHDRAWAL = 100.0


def get_account(account_number):
    return accounts.get(account_number)


def check_pin(account_number, pin):
    account = get_account(account_number)
    return account is not None and pin == account["pin"]


def get_name(account_number):
    return accounts[account_number]["name"]


def get_balance(account_number):
    return accounts[account_number]["balance"]


def deposit(account_number, amount):
    account = get_account(account_number)
    if account is None:
        return False, "Account not found."
    if amount <= 0:
        return False, "Deposit amount must be greater than zero."

    account["balance"] += amount
    return True, f"Deposited {amount:.2f}. New balance: {account['balance']:.2f}"


def withdraw(account_number, amount):
    account = get_account(account_number)
    if account is None:
        return False, "Account not found."
    if amount <= 0:
        return False, "Withdrawal amount must be greater than zero."
    if amount < MIN_WITHDRAWAL:
        return False, f"Minimum withdrawal is {MIN_WITHDRAWAL:.2f}."
    if amount > account["balance"]:
        return False, "Insufficient balance."

    account["balance"] -= amount
    return True, f"Withdrew {amount:.2f}. New balance: {account['balance']:.2f}"
