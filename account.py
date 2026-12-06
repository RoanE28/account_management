from system_values import SystemValues


class Account:
    def __init__(self, account_number, customer, account_type):
        self.account_number = account_number
        self.customer = customer
        self.balance = 0
        self.transactions = []
        self.account_type = account_type

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(
            f"Deposit: {SystemValues.currency}{amount}"
        )

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            self.transactions.append(
                f"Withdraw: - {SystemValues.currency}{amount}"
            )

    def display(self):
        print(f"Account Number: {self.account_number}")
        print(f"Customer: {self.customer.name}")
        print(f"Balance: {SystemValues.currency}{self.balance:.2f}")