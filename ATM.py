# Author: Your Name
# Description: Simulates ATM functionalities like balance check, deposit, and withdrawal.

# ------------------------------
# FILE HANDLING: Store balance in a text file
# ------------------------------

BALANCE_FILE = "balance.txt"

# Initialize balance if file does not exist
def initialize_balance():
    try:
        with open(BALANCE_FILE, "r") as file:
            balance = float(file.read().strip())
    except FileNotFoundError:
        balance = 1000.0  # default balance
        with open(BALANCE_FILE, "w") as file:
            file.write(str(balance))
    return balance

# Save balance to file
def update_balance(balance):
    with open(BALANCE_FILE, "w") as file:
        file.write(str(balance))


# ------------------------------
# ATM Functionalities
# ------------------------------

def check_balance(balance):
    print(f"\n💰 Your current balance is: ₹{balance:.2f}\n")

def deposit(balance):
    try:
        amount = float(input("Enter amount to deposit: ₹"))
        if amount <= 0:
            print("❌ Deposit amount must be positive.\n")
        else:
            balance += amount
            update_balance(balance)
            print(f"✅ ₹{amount:.2f} deposited successfully!\n")
    except ValueError:
        print("❌ Invalid amount entered.\n")
    return balance

def withdraw(balance):
    try:
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("❌ Withdrawal amount must be positive.\n")
        elif amount > balance:
            print("❌ Insufficient funds!\n")
        else:
            balance -= amount
            update_balance(balance)
            print(f"✅ ₹{amount:.2f} withdrawn successfully!\n")
    except ValueError:
        print("❌ Invalid amount entered.\n")
    return balance


# ------------------------------
# Main Program Loop
# ------------------------------

def atm_menu():
    print("\n===== 💳 ATM INTERFACE SIMULATION =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    print("=======================================")

def main():
    balance = initialize_balance()
    while True:
        atm_menu()
        choice = input("Select an option (1-4): ")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        elif choice == "4":
            print("\nThank you for using our ATM. Have a great day! 😊")
            break
        else:
            print("❌ Invalid choice. Please enter 1-4.\n")

if __name__ == "__main__":
    main()
