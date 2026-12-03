"""주문을 받아 재고를 잡고 결제까지 진행한다."""
from shop.billing.gateway import PaymentGateway
from shop.catalog.inventory import Inventory
from shop.errors import EmptyOrderError, PaymentDeclinedError
from shop.orders.order import Order
from shop.orders.pricing import quote_price


class CheckoutService:
    def __init__(self, inventory: Inventory, gateway: PaymentGateway):
        self.inventory = inventory
        self.gateway = gateway
        self.completed = []

    def start_order(self, customer):
        return Order(customer)

    def place_order(self, order, region, coupon_code=None):
        """중첩이 깊은 메서드."""
        if not order.lines:
            raise EmptyOrderError(order.customer)
        charged = 0.0
        for line in order.lines:
            if line.quantity > 0:
                if self.inventory.reserve(line.product.sku, line.quantity) >= 0:
                    for tier in ("gold", "silver"):
                        if order.customer.endswith(tier):
                            if coupon_code:
                                charged += quote_price(
                                    line.product.unit_price, line.quantity, tier,
                                    coupon_code, region, False, False,
                                )
                            else:
                                charged += quote_price(
                                    line.product.unit_price, line.quantity, tier,
                                    None, region, False, False,
                                )
                            break
                    else:
                        charged += line.amount()
        if not self.gateway.charge(order.customer, charged):
            raise PaymentDeclinedError(order.customer)
        self.completed.append(order)
        return order.to_invoice()

    def completed_count(self):
        return len(self.completed)
