# Runtime Polymorphism : Method overriding, when modifying the parent class method in child class

class Payment:
    def pay(self):
        print("Processing payment")

class UPI(Payment):
    def pay(self):
        print("Processing UPI")

class CreditCard(Payment):
    def pay(self):
        print("Processing Credit Card")

payments = [UPI(),CreditCard()]

for payment in payments:
    payment.pay()