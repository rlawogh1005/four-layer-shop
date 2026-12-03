"""쇼핑몰 전체가 쓰는 예외 목록."""


class ShopError(Exception):
    """모든 예외의 뿌리."""


# 상품·재고
class UnknownProductError(ShopError):
    pass


class OutOfStockError(ShopError):
    pass


class DiscontinuedProductError(ShopError):
    pass


class DuplicateSkuError(ShopError):
    pass


class InvalidSkuError(ShopError):
    pass


class NegativeQuantityError(ShopError):
    pass


class ZoneFullError(ShopError):
    pass


class UnknownZoneError(ShopError):
    pass


class UnknownSupplierError(ShopError):
    pass


class SupplierSuspendedError(ShopError):
    pass


class ReorderPointInvalidError(ShopError):
    pass


class PriceNotSetError(ShopError):
    pass


# 주문
class EmptyOrderError(ShopError):
    pass


class OrderAlreadyPlacedError(ShopError):
    pass


class OrderCancelledError(ShopError):
    pass


class OrderNotFoundError(ShopError):
    pass


class LineLimitExceededError(ShopError):
    pass


class QuantityLimitExceededError(ShopError):
    pass


class UnknownCustomerError(ShopError):
    pass


class CustomerBlockedError(ShopError):
    pass


class AddressMissingError(ShopError):
    pass


class RegionNotServedError(ShopError):
    pass


# 가격
class UnknownCouponError(ShopError):
    pass


class CouponExpiredError(ShopError):
    pass


class CouponAlreadyUsedError(ShopError):
    pass


class CouponNotApplicableError(ShopError):
    pass


class DiscountLimitExceededError(ShopError):
    pass


class UnknownTierError(ShopError):
    pass


class TaxRateMissingError(ShopError):
    pass


class CurrencyMismatchError(ShopError):
    pass


# 결제·청구
class PaymentDeclinedError(ShopError):
    pass


class PaymentTimeoutError(ShopError):
    pass


class CardExpiredError(ShopError):
    pass


class LimitExceededError(ShopError):
    pass


class DuplicateChargeError(ShopError):
    pass


class RefundRejectedError(ShopError):
    pass


class RefundWindowClosedError(ShopError):
    pass


class InvoiceNotFoundError(ShopError):
    pass


class InvoiceAlreadyIssuedError(ShopError):
    pass


class InvoiceVoidedError(ShopError):
    pass


class GatewayUnavailableError(ShopError):
    pass


class GatewayResponseInvalidError(ShopError):
    pass


# 오류 코드 표: 응답에 실을 코드와 예외를 잇는다.
ERROR_CODES = {
    "E001": UnknownProductError,
    "E002": OutOfStockError,
    "E003": DiscontinuedProductError,
    "E004": DuplicateSkuError,
    "E005": InvalidSkuError,
    "E006": NegativeQuantityError,
    "E007": ZoneFullError,
    "E008": UnknownZoneError,
    "E009": UnknownSupplierError,
    "E010": SupplierSuspendedError,
    "E011": ReorderPointInvalidError,
    "E012": PriceNotSetError,
    "E013": EmptyOrderError,
    "E014": OrderAlreadyPlacedError,
    "E015": OrderCancelledError,
    "E016": OrderNotFoundError,
    "E017": LineLimitExceededError,
    "E018": QuantityLimitExceededError,
    "E019": UnknownCustomerError,
    "E020": CustomerBlockedError,
    "E021": AddressMissingError,
    "E022": RegionNotServedError,
    "E023": UnknownCouponError,
    "E024": CouponExpiredError,
    "E025": CouponAlreadyUsedError,
    "E026": CouponNotApplicableError,
    "E027": DiscountLimitExceededError,
    "E028": UnknownTierError,
    "E029": TaxRateMissingError,
    "E030": CurrencyMismatchError,
    "E031": PaymentDeclinedError,
    "E032": PaymentTimeoutError,
    "E033": CardExpiredError,
    "E034": LimitExceededError,
    "E035": DuplicateChargeError,
    "E036": RefundRejectedError,
    "E037": RefundWindowClosedError,
    "E038": InvoiceNotFoundError,
    "E039": InvoiceAlreadyIssuedError,
    "E040": InvoiceVoidedError,
    "E041": GatewayUnavailableError,
    "E042": GatewayResponseInvalidError,
}


def code_of(error):
    for code, kind in ERROR_CODES.items():
        if isinstance(error, kind):
            return code
    return "E000"
