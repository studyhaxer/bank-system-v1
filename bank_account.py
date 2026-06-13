from datetime import datetime
class BankAccount:
    def __init__(self, owner, opening_balance=0):
        self.owner = owner
        self._balance = opening_balance         
        self._transaction_history = []

    @property
    def balance(self):                           
        return self._balance

    def deposit(self, amount):                   
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        self._record_transaction("deposit", amount)
        print(f"Deposited: {amount:.2f} | New Balance: {self._balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        self._record_transaction("withdrawal", amount)
        print(f"Withdrawn: {amount:.2f} | New Balance: {self._balance:.2f}")

    def _record_transaction(self, txn_type, amount):   
        self._transaction_history.append({
            "type": txn_type,
            "amount": amount,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    def get_history(self):
        if not self._transaction_history:
            print("No transactions yet.")
            return
        for txn in self._transaction_history:
            print(f"[{txn['time']}] {txn['type'].capitalize()}: {txn['amount']:.2f}")