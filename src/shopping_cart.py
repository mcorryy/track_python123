from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    price: float
    quantity: int


class ShoppingCart:
    """E-commerce shopping cart applying tiered discounts and delivery fees."""

    def __init__(self) -> None:
        self.items: list[CartItem] = []

    def add_item(self, item: CartItem) -> None:
        # Rejects items with non-positive price or quantity
        if item.price > 0 and item.quantity > 0:
            self.items.append(item)

    def calculate_total(self) -> float:
        subtotal = sum(item.price * item.quantity for item in self.items)
        total_items = sum(item.quantity for item in self.items)

        # Rule 1: 10% discount on orders of 200 PLN or more
        if subtotal >= 200.0:
            subtotal *= 0.90

        # Rule 2: Free shipping for 5+ items or empty cart, else 15 PLN flat fee
        shipping = 0.0 if (total_items >= 5 or not self.items) else 15.0

        return subtotal + shipping
