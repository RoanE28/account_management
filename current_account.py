from account import Account
from system_values import SystemValues

class CurrentAccount(Account):
    def __init__(self, account_number, customer, overdraft_limit=1000):
        super().__init__(account_number, customer, "Current")

        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if self.balance - amount < -self.overdraft_limit:
            print("\nOverdraft limit exceeded")
            return False

        self.balance -= amount

        self.transactions.append(
                f"Withdraw: - {SystemValues.currency}{amount}"
            )
        return True
    
    def to_dict(self):
        return {
            "account_type": self.account_type,
            "account_number": self.account_number,
            "customer_id": self.customer.customer_id,
            "balance": self.balance,
            "overdraft_limit": self.overdraft_limit,
            "transactions": self.transactions
        }
    def display(self):
        print("\n╔══════════════════════════════════════╗")
        print("║           ACCOUNT DETAILS            ║")
        print("╠══════════════════════════════════════╣")
        print(f"║ Account Number : {self.account_number:<20}║")
        print(f"║ Account Type   : {self.account_type:<20}║")
        print(f"║ Customer       : {self.customer.name:<20}║")
        print(f"║ Balance        : {SystemValues.currency}{self.balance:<19.2f}║")
        print(f"║ Overdraft Limit: {self.overdraft_limit:<20}║")
        print("╚══════════════════════════════════════╝")