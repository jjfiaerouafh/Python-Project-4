# ONLINE PAYMENT SYSTEM
# Base Class
class Payment:
    def pay(self, amount):
        print("Processing payment of", amount)
# Subclass 1
class CreditCardPayment(Payment):
    def pay(self, amount):
        print("Paid ₹", amount, "using Credit Card.")
        print("Transaction includes 2% service charge.")
# Subclass 2
class UPIPayment(Payment):
    def pay(self, amount):
        print("Paid ₹", amount, "using UPI.")
        print("Fast and secure transaction.")
# Subclass 3
class WalletPayment(Payment):
    def pay(self, amount):
        print("Paid ₹", amount, "using Wallet.")
        print("Cashback applied!")
# Polymorphism in Action
def process_payment(payment_method, amount):
    payment_method.pay(amount)
# Creating Objects
credit = CreditCardPayment()
upi = UPIPayment()
wallet = WalletPayment()
# Processing Payments
process_payment(credit, 1000)
print()
process_payment(upi, 500)
print()
process_payment(wallet, 750)