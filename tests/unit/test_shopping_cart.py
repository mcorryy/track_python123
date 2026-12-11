import pytest

from src.shopping_cart import CartItem, ShoppingCart

pytestmark = pytest.mark.unit


class TestShoppingCartMutation:
    def test_empty_cart_returns_zero_total_and_free_shipping(self) -> None:
        cart = ShoppingCart()
        assert cart.calculate_total() == 0.0
        assert len(cart.items) == 0

    def test_should_ignore_items_with_zero_or_negative_price(self) -> None:
        cart = ShoppingCart()
        cart.add_item(CartItem(name="Freebie", price=0.0, quantity=1))
        cart.add_item(CartItem(name="Negative", price=-10.0, quantity=1))
        assert len(cart.items) == 0
        assert cart.calculate_total() == 0.0

    def test_should_ignore_items_with_zero_or_negative_quantity(self) -> None:
        cart = ShoppingCart()
        cart.add_item(CartItem(name="Zero Qty", price=50.0, quantity=0))
        cart.add_item(CartItem(name="Negative Qty", price=50.0, quantity=-3))
        assert len(cart.items) == 0
        assert cart.calculate_total() == 0.0

    def test_subtotal_under_200_with_fewer_than_five_items_incurs_standard_shipping(self) -> None:
        cart = ShoppingCart()
        cart.add_item(CartItem(name="Book", price=50.0, quantity=2))  # Subtotal = 100.0, items = 2
        # No discount (100.0), shipping = 15.0 -> Total = 115.0
        assert cart.calculate_total() == 115.0

    def test_subtotal_just_below_threshold_receives_no_discount(self) -> None:
        cart = ShoppingCart()
        cart.add_item(CartItem(name="Item", price=199.99, quantity=1))
        # 199.99 + 15.0 shipping = 214.99
        assert pytest.approx(cart.calculate_total(), rel=1e-4) == 214.99

    def test_subtotal_exactly_at_threshold_receives_ten_percent_discount(self) -> None:
        cart = ShoppingCart()
        cart.add_item(
            CartItem(name="Course", price=100.0, quantity=2)
        )  # Subtotal = 200.0, items = 2
        # 200.0 * 0.90 = 180.0; + 15.0 shipping = 195.0
        assert pytest.approx(cart.calculate_total(), rel=1e-4) == 195.0

    def test_five_or_more_items_grants_free_shipping_below_discount_threshold(self) -> None:
        cart = ShoppingCart()
        cart.add_item(
            CartItem(name="Sticker", price=10.0, quantity=5)
        )  # Subtotal = 50.0, items = 5
        # Total items >= 5 -> shipping = 0.0, no discount -> Total = 50.0
        assert cart.calculate_total() == 50.0

    def test_four_items_incurs_standard_shipping_fee(self) -> None:
        cart = ShoppingCart()
        cart.add_item(
            CartItem(name="Sticker", price=10.0, quantity=4)
        )  # Subtotal = 40.0, items = 4
        # 40.0 + 15.0 shipping = 55.0
        assert cart.calculate_total() == 55.0

    def test_combined_discount_and_free_shipping(self) -> None:
        cart = ShoppingCart()
        cart.add_item(
            CartItem(name="Premium Item", price=50.0, quantity=6)
        )  # Subtotal = 300.0, items = 6
        # 300.0 * 0.90 = 270.0; items >= 5 -> shipping = 0.0 -> Total = 270.0
        assert pytest.approx(cart.calculate_total(), rel=1e-4) == 270.0
