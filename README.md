# four-layer-shop

코드 구조 시각화 도구에 등록해 보는 연습용 저장소다. 작은 쇼핑몰 주문 처리 코드이고,
디렉터리 → 파일 → 클래스 → 함수·메서드 네 계층마다 품질 문제가 하나씩 드러나도록 일부러 심어 두었다.

```
shop/
├── __main__.py          실행 예
├── errors.py            예외 43개와 오류 코드 표
├── catalog/
│   ├── product.py       Product, Category
│   └── inventory.py     Inventory
├── orders/
│   ├── order.py         Order, OrderLine
│   ├── pricing.py       quote_price
│   └── checkout.py      CheckoutService
└── billing/
    ├── invoice.py       Invoice
    └── gateway.py       PaymentGateway
```

## 심어 둔 문제

| 계층 | 위치 | 문제 |
| --- | --- | --- |
| 디렉터리 | `shop/` | 프로젝트의 클래스가 51개로 기준(50개)을 넘는다 |
| 파일 | `shop/billing/invoice.py` | 같은 호출(`write`)을 줄마다 되풀이한다 |
| 클래스 | `Inventory` | 메서드들이 서로 다른 필드만 건드린다 (LCOM 19, 기준 10) |
| 함수 | `quote_price` | 길고, 인자가 7개이고, 분기가 많다 |
| 메서드 | `CheckoutService.place_order` | 길고, 분기가 많고, 남의 데이터를 더 많이 쓴다 |

응집도(LCOM)는 클래스마다 다르게 나온다. `Product`, `Order`, `OrderLine`, `Invoice`, `PaymentGateway`는 0,
`CheckoutService`는 1, `Inventory`는 19다. `Category`는 일반 메서드가 하나뿐이라 값이 나오지 않는다.

## 실행

```
python -m shop
```

Python 3.8 이상, 외부 패키지 없음.
