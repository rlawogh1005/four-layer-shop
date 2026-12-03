"""결제 대행."""


class PaymentGateway:
    def __init__(self, limit):
        self.limit = limit
        self.charges = []

    def charge(self, customer, amount):
        if amount > self.limit:
            return False
        self.charges.append((customer, amount))
        return True

    def refund(self, customer):
        refunded = [amount for name, amount in self.charges if name == customer]
        self.charges = [(name, amount) for name, amount in self.charges if name != customer]
        return sum(refunded)

    def charged_total(self):
        return sum(amount for _, amount in self.charges)
