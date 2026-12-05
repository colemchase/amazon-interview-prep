from dataclasses import dataclass
from math import ceil

@dataclass
class LineItem:
    product_id: str
    price: int
    currency: str
    quantity: int
    discount: int = 0


@dataclass
class Cart:
    items: list[LineItem]


    def get_price(self):
        res = 0
        for item in self.items:
            res += ceil((100 - item.discount) * (item.price * item.quantity) / 100)
        return res