# class SystemValues:
#     def __init__(self, account_number_seed):
#         self.account_number_seed = account_number_seed
class SystemValues:
    account_number_seed = 1000
    customer_number_seed = 1
    currency = "$"
    accounts_json = "accounts.json"
    customers_json = "customers.json"

    def to_dict(self):
        return {
            "account_number_seed": self.account_number_seed,
            "customer_number_seed": self.customer_number_seed,
            "currency": self.currency
        }