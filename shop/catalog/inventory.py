"""재고 관리."""
from shop.errors import OutOfStockError, UnknownProductError


class Inventory:
    """서로 다른 필드만 건드리는 메서드 여섯 개가 한 클래스에 모여 있다."""

    def __init__(self):
        self.stock = {}
        self.suppliers = {}
        self.price_history = []
        self.audit_log = []
        self.zones = {}
        self.reorder_points = {}

    def receive(self, sku, quantity):
        self.stock[sku] = self.stock.get(sku, 0) + quantity
        return self.stock[sku]

    def reserve(self, sku, quantity):
        if sku not in self.stock:
            raise UnknownProductError(sku)
        if self.stock[sku] < quantity:
            raise OutOfStockError(sku)
        self.stock[sku] -= quantity
        return self.stock[sku]

    def register_supplier(self, sku, supplier):
        self.suppliers[sku] = supplier
        return supplier

    def record_price(self, sku, price):
        self.price_history.append((sku, price))
        return len(self.price_history)

    def write_audit(self, message):
        self.audit_log.append(message)
        return len(self.audit_log)

    def assign_zone(self, sku, zone):
        self.zones[sku] = zone
        return zone

    def set_reorder_point(self, sku, level):
        self.reorder_points[sku] = level
        return level
