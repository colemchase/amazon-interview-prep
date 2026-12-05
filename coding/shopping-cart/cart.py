from dataclasses import dataclass

@dataclass
class LineItem:
    product_id: str
    price: int
    currency: str
    discount: int
    quantity: int


@dataclass
class Cart:
    items: list[LineItem]


    def get_price(self, discount=True):
        res = 0

        for item in self.items:
            curr = item.price * item.quantity 
            curr *= (100 - item.discount) // 100  if discount else 1
            res += curr
        return res





    
    








