import json

from account import Account
from current_account import CurrentAccount
from customer import Customer
from savings_account import SavingsAccount
from system_values import SystemValues

class BankSystem:
    def __init__(self):
        self.customers = []
        self.accounts = []
        self.system_values = SystemValues

        self.load()

    def load(self):
        self.load_system_values()
        self.load_customers()
        self.load_accounts()

    def load_system_values(self):
        try:
            with open("system_values.json", "r") as file:
                data = json.load(file)

                SystemValues.customer_number_seed = data["customer_number_seed"]
                SystemValues.account_number_seed = data["account_number_seed"]
                SystemValues.currency = data["currency"]

        except FileNotFoundError:
            SystemValues.customer_number_seed = 10000
            SystemValues.account_number_seed = 1
            SystemValues.currency = "$"
            self.save_system_values()
            print("System values file not found. Using defaults.")

    def save_system_values(self):
        # data = self.system_values.to_dict()
        data = {
            "account_number_seed": self.system_values.account_number_seed,
            "customer_number_seed": self.system_values.customer_number_seed,
            "currency": self.system_values.currency
        }
        with open("system_values.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_customers(self):
        try:
            with open(SystemValues.customers_json, "r") as file:
                data = json.load(file)

                for customer_data in data:

                    customer = Customer(
                        customer_data["customer_id"],
                        customer_data["name"]
                    )

                    self.customers.append(customer)        
        except FileNotFoundError:
            print("No customers found.")

    def save_customers(self):
        data = [customer.to_dict() for customer in self.customers]
        with open(SystemValues.customers_json, "w") as file:
            json.dump(data, file, indent=4)
        self.save_system_values()

    def load_accounts(self):
        try:
            with open(SystemValues.accounts_json, "r") as file:
                data = json.load(file)

                for account_data in data:

                    customer = self.find_customer(
                        account_data["customer_id"]
                    )

                    if customer is None:
                        continue

                    if account_data["account_type"] == "Savings":

                        account = SavingsAccount(
                            account_data["account_number"],
                            customer,
                            account_data["interest_rate"]
                        )

                    elif account_data["account_type"] == "Current":

                        account = CurrentAccount(
                            account_data["account_number"],
                            customer,
                            account_data["overdraft_limit"]
                        )

                    else:
                        continue

                    account.balance = account_data["balance"]
                    account.transactions = account_data["transactions"]

                    self.accounts.append(account)

        except FileNotFoundError:
            print("No accounts found.")

    def save_accounts(self):
        data = [account.to_dict() for account in self.accounts]
        with open(SystemValues.accounts_json, "w") as file:
            json.dump(data, file, indent=4)        
        self.save_system_values()

    def create_customer(self):
        customer_id = SystemValues.customer_number_seed + 1

        name = input("Enter customer name: ")

        customer = Customer(customer_id, name)
        if customer is not None:
            self.customers.append(customer)
            SystemValues.customer_number_seed += 1
            self.save_customers()
            print("\nCustomer created successfully")
            customer.display()

    def view_customers(self):
        for customer in self.customers:
            customer.display()

    def find_customer(self, customer_id):
        for customer in self.customers:

            if customer.customer_id == customer_id:
                return customer

        return None
    
    def create_account(self):
        customer_id = int(input("Enter customer ID: "))

        customer = None

        for c in self.customers:
            if c.customer_id == customer_id:
                customer = c
                break

        if customer is None:
            print("Customer not found")
            return
        
        print("\nAccount Types\n")
        print("1. Savings")
        print("2. Current\n")

        account_type = int(input("Select option: "))

        account_number = SystemValues.account_number_seed
        SystemValues.account_number_seed += 1
        if account_type == 1:
            account = SavingsAccount(account_number, customer)
        else:
            account = CurrentAccount(account_number, customer)
            

        if account is not None:
            SystemValues.account_number_seed += 1
            self.accounts.append(account)
            self.save_accounts()
            print("Account created")
            account.display()
    
    def find_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account

        return None
    
    def deposit_funds(self):
        account_number = int(input("Account Number: "))

        account = self.find_account(account_number)

        if account is None:
            print("Account not found")
            return

        amount = float(input("Amount: "))

        account.deposit(amount)
        
        self.save_accounts()

        print("Deposit successful")

    def view_accounts(self):
        for account in self.accounts:
            account.display()
            print()

    def withdraw_funds(self):
        account_number = int(input("Account Number: "))

        account = self.find_account(account_number)

        if account is None:
            print("Account not found")
            return

        amount = float(input("Amount: "))        

        account.withdraw(amount)
        self.save_accounts()

    def view_transactions(self):
        account_number = int(input("Account Number: "))

        account = self.find_account(account_number)

        if account is None:
            print("Account not found")
            return
        
        print("\n╔══════════════════════════════════════╗")
        print(f"║    ACCOUNT TRANSACTIONS ({account.account_number})       ║")
        print("╠══════════════════════════════════════╣")

        for t in account.transactions:
            print(f"║ {t:<37}║")
        print("╚══════════════════════════════════════╝")


    # def calculate_interest(self):
    #     account_number = int(input("Account Number: "))

    #     account = self.find_account(account_number)

    #     if account is None:
    #         print("Account not found")
    #         return

    #     if account.account_type == "Savings":
    #         account.calculate_interest() 
    #         self.save_accounts()
    #     else:
    #         print("Not a savings account")
     

    #     account.calculate_interest()
    # def calculate_interest_all(self):
    #     for account in self.accounts:
    #         if account.account_type == "Savings":
    #             account.calculate_interest()

    #     self.save_accounts()
    #     return True

    def run(self):

        while True:
            print()
            print("===== ACCOUNT MANAGEMENT SYSTEM =====")
            print("1. Create Customer")
            print("2. Create Account")
            print("3. Deposit Funds")
            print("4. Withdraw Funds")
            print("5. View Customers")
            print("6. View Accounts")
            print("7. View Transactions")
            # print("7. Calculate Interest")
            # print("8. Calculate Interest All")
            print("0. Exit")

            choice = input("Select option: ")

            if choice == "1":
                self.create_customer()

            elif choice == "2":
                self.create_account()

            elif choice == "3":
                self.deposit_funds()

            elif choice == "4":
                self.withdraw_funds()

            elif choice == "5":
                self.view_customers()

            elif choice == "6":
                self.view_accounts()
                
            elif choice == "7":
                self.view_transactions()
            # elif choice == "7":
            #     self.calculate_interest()
            # elif choice == "8":
            #     self.calculate_interest_all()

            elif choice == "0":
                print("Goodbye")
                break

            else:
                print("Invalid option")