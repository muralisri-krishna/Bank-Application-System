# ============================================================
#                🏦 BANK APPLICATION PROJECT 🏦
# Project Name: Bank Application
# Developed by: Murali Sri Krishna
# Institution: Centurion University
# ============================================================
# 🔹 What we used:
# - Python Standard Library (no external libraries or frameworks required)
# - Tools: Any Python IDE or Code Editor (like VS Code / PyCharm / IDLE)
# - No frameworks are used (pure Python project)
# - Basic programming concepts used:
#     * Dictionaries for data storage
#     * Functions for modular design
#     * Conditional statements (if-elif-else)
#     * Loops for continuous menu operation
#     * Exit() function to stop program execution
# ============================================================


# -------------------- Creating Tables --------------------
# accounts_table = {account_number : password}
# users_table = {account_number : [balance, Name, Email]}

accounts_table = {
    123: 456,
    1235: 457
}

users_table = {
    123: [1000, "Srinu Babu", "srinubabu@gmail.com"],
    1235: [500, "Siva", "siva@gmail.com"]
}


# ============================================================
#                     FUNCTION DEFINITIONS
# ============================================================


# -------------------- Login Function --------------------
def login(username: int, password: int):
    """
    This function checks if the entered username (account number)
    exists in accounts_table and validates the password.

    Conditions used:
    - if username in accounts_table → to check account existence
    - nested if password == accounts_table[username] → to validate credentials
    """
    if username in accounts_table:  # checking if the account exists
        if password == accounts_table[username]:  # checking the password correctness
            print("Login Successful ✅")
            return True
        else:
            print("Incorrect Password ❌")
            return False
    else:
        print("User not found ❌")
        return False


# -------------------- Withdraw Function --------------------
def withdraw(account: int, withdraw_amount: int):
    """
    This function allows users to withdraw money from their account.
    Conditions:
    - account existence
    - sufficient balance
    - update balance after withdrawal
    """
    # checking account in users table
    if account in users_table:
        amount = users_table[account][0]
        # checking amount is sufficient or not
        if amount >= withdraw_amount:
            users_table[account][0] -= withdraw_amount
            print(f"{withdraw_amount} withdrawn successfully 💸")
            print(f"Current balance is: {users_table[account][0]}")
        else:
            print("Insufficient balance ❌")
    else:
        print("User not found ❌")


# -------------------- Deposit Function --------------------
def deposit(account: int, deposit_amount: int):
    """
    This function deposits money into the user's account.
    Conditions:
    - account should exist
    - deposit amount should be positive
    """
    # checking account in users table
    if account in users_table:
        # validating amount
        if deposit_amount > 0:
            users_table[account][0] += deposit_amount
            print(f"{deposit_amount} deposited successfully 💰")
            print(f"Current balance is: {users_table[account][0]}")
        else:
            print("Invalid deposit amount ❌")
    else:
        print("User not found ❌")


# -------------------- Transfer Function --------------------
def transfer(sender: int, receiver: int, transfer_amount: int):
    """
    This function transfers money from one account to another.
    Conditions:
    - sender and receiver must exist in users_table
    - sender must have enough balance
    - updates both sender and receiver balances
    """
    if sender in users_table:
        amount = users_table[sender][0]
        if receiver in users_table:
            # checking amount is sufficient or not
            if amount >= transfer_amount:
                users_table[sender][0] -= transfer_amount
                users_table[receiver][0] += transfer_amount
                print(f"{transfer_amount} transferred successfully 🔁")
                print(f"Your current balance: {users_table[sender][0]}")
            else:
                print("Insufficient balance ❌")
        else:
            print("Receiver account not found ❌")
    else:
        print("User not found ❌")


# -------------------- Mini Statement Function --------------------
def ministatement(account: int):
    """
    Displays a mini statement for the account.
    (Currently under development – can later be updated to store transaction history)
    """
    if account in users_table:
        print("Mini Statement Page (Under Development 🛠️)")
        print(f"Current balance: {users_table[account][0]}")
    else:
        print("User not found ❌")


# -------------------- Balance Enquiry Function --------------------
def balanceEnquiry(account: int):
    """
    Displays current available balance.
    """
    if account in users_table:
        print(f"Current balance is: {users_table[account][0]} 💵")
    else:
        print("User not found ❌")


# -------------------- Logout Function --------------------
def logout():
    """
    Logs the user out of the application.
    Uses exit() function from Python standard library to terminate program.
    """
    print("Logout Successfully 👋")
    exit()


# ============================================================
#                     MAIN PROGRAM FLOW
# ============================================================

# The below block runs only if this file is executed directly.
# It ensures modularity and prevents accidental execution when imported.
if __name__ == "__main__":

    # Welcome message displayed once at program start
    print("Welcome to Codegnan Bank Application 🏦")

    # Taking input from user for login credentials
    username = int(input("Enter your account number: "))
    password = int(input("Enter your password: "))

    # login() returns True or False depending on credentials
    login_val = login(username=username, password=password)

    # if login is successful, enter main menu loop
    while login_val:
        # Displaying operations menu using print statements
        operations = (
            "1. Withdraw \n"
            "2. Deposit \n"
            "3. Transfer \n"
            "4. Mini Statement \n"
            "5. Balance Enquiry \n"
            "6. Logout \n"
        )
        print(operations)

        # Taking choice input from user
        choice = int(input("Select your operation (1-6): "))

        # Conditional statements to handle user choice
        if choice == 1:
            amount = int(input("Enter your withdraw amount: "))
            withdraw(account=username, withdraw_amount=amount)

        elif choice == 2:
            amount = int(input("Enter your deposit amount: "))
            deposit(account=username, deposit_amount=amount)

        elif choice == 3:
            receiver = int(input("Enter receiver account number: "))
            amount = int(input("Enter your transfer amount: "))
            transfer(sender=username, receiver=receiver, transfer_amount=amount)

        elif choice == 4:
            ministatement(account=username)

        elif choice == 5:
            balanceEnquiry(account=username)

        elif choice == 6:
            logout()

        else:
            # if user enters invalid option
            print("Select your operation between 1 - 6 ❗")

# ============================================================
#                  END OF PROGRAM FILE
# ============================================================
