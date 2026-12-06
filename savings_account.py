from account import Account
from system_values import SystemValues

class SavingsAccount(Account):
    def __init__(self, account_number, customer, interest_rate=5):
        super().__init__(account_number, customer, "Savings")

        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self.balance * (self.interest_rate / 100)
    
    def to_dict(self):
        return {
            "account_type": self.account_type,
            "account_number": self.account_number,
            "customer_id": self.customer.customer_id,
            "balance": self.balance,
            "interest_rate": self.interest_rate,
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
        print(f"║ Interest Rate  : {self.interest_rate:<20}║")
        print("╚══════════════════════════════════════╝")