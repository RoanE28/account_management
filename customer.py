class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name

    def display(self):
        print("\n╔══════════════════════════════════════╗")
        print("║          CUSTOMER DETAILS           ║")
        print("╠══════════════════════════════════════╣")
        print(f"║ Customer ID : {self.customer_id:<21}║")
        print(f"║ Name        : {self.name:<21}║")
        print("╚══════════════════════════════════════╝")

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name
        }