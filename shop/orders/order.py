"""주문과 주문 줄."""
from shop.billing.invoice import Invoice
from shop.orders.pricing import round_money


class OrderLine:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def amount(self):
        return self.product.price_for(self.quantity)

    def describe(self):
        return f"{self.product.label()} x {self.quantity}"


class Order:
    def __init__(self, customer):
        self.customer = customer
        self.lines = []

    def add_line(self, product, quantity):
        self.lines.append(OrderLine(product, quantity))
        return len(self.lines)

    def total(self):
        return round_money(sum(line.amount() for line in self.lines))

    def summary(self):
        return [line.describe() for line in self.lines]

    def to_invoice(self):
        return Invoice(self.customer, self.summary(), self.total())
