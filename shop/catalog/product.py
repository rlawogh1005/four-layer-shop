"""상품과 분류."""


class Product:
    """메서드들이 필드를 함께 쓰는 클래스."""

    def __init__(self, sku, name, unit_price):
        self.sku = sku
        self.name = name
        self.unit_price = unit_price

    def price_for(self, quantity):
        return self.unit_price * quantity

    def discounted(self, rate):
        return round(self.unit_price * (1 - rate), 2)

    def is_premium(self):
        return self.unit_price >= 100

    def label(self):
        mark = "*" if self.unit_price >= 100 else ""
        return f"[{self.sku}] {self.name}{mark}"


class Category:
    """일반 메서드가 하나뿐인 클래스."""

    def __init__(self, title):
        self.title = title
        self.products = []

    def add(self, product):
        self.products.append((self.title, product))
        return len(self.products)
