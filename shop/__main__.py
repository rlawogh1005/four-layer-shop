"""실행 예: python -m shop"""
import tempfile

from shop.billing.gateway import PaymentGateway
from shop.billing.invoice import export_invoice
from shop.catalog.inventory import Inventory
from shop.catalog.product import Category, Product
from shop.errors import ShopError, code_of
from shop.orders.checkout import CheckoutService


def stock_up(inventory, product, quantity, supplier, zone):
    inventory.receive(product.sku, quantity)
    inventory.register_supplier(product.sku, supplier)
    inventory.record_price(product.sku, product.discounted(0.1))
    inventory.assign_zone(product.sku, zone)
    inventory.set_reorder_point(product.sku, 5 if product.is_premium() else 20)
    inventory.write_audit(f"{product.sku} 입고 {quantity}")


def main():
    keyboard = Product("KB-1", "키보드", 120.0)
    cable = Product("CB-1", "케이블", 8.0)
    Category("주변기기").add(keyboard)

    inventory = Inventory()
    stock_up(inventory, keyboard, 10, "한빛상사", "A-1")
    stock_up(inventory, cable, 50, "두리전자", "B-4")

    gateway = PaymentGateway(limit=5000)
    service = CheckoutService(inventory, gateway)
    order = service.start_order("kim-gold")
    order.add_line(keyboard, 2)
    order.add_line(cable, 5)
    try:
        invoice = service.place_order(order, "KR", "WELCOME")
    except ShopError as error:
        print("주문 실패", code_of(error))
        return
    print(invoice.render())
    print("결제 합계", gateway.charged_total(), "완료 주문", service.completed_count())
    with tempfile.TemporaryDirectory() as folder:
        print("저장", export_invoice(invoice, f"{folder}/invoice.txt").rsplit("/", 1)[-1])
    print("환불", gateway.refund("kim-gold"))


if __name__ == "__main__":
    main()
