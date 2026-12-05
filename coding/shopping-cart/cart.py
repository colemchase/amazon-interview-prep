from dataclasses import dataclass

@dataclass
class LineItem:
    product_id: str
    discound_code: str
    quantity: int

