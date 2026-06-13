from bank_account import BankAccount
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def show_menu(account):
    while True:
        print(f"\n--- {account.owner}'s Account | Balance: {account.balance:.2f} ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transaction History")
        print("4. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            amount = get_float("Deposit amount: ")
            try:
                account.deposit(amount)
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "2":
            amount = get_float("Withdrawal amount: ")
            try:
                account.withdraw(amount)
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "3":
            account.get_history()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1–4.")

def main():
    name = input("Please Account owner name: ")
    opening = get_float("Enter Opening balance: ")
    account = BankAccount(name, opening)
    show_menu(account)

if __name__ == "__main__":
    main()