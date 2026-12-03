
"""UI - product details and add-to-cart tests."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_product_add_quantity_three_updates_cart_badge(page):
    """Goal: verify adding a product with the selected quantity.
    Precondition: the product 'Claw Hammer' exists.
    Expected: the cart badge displays quantity 3."""

    product = (
        HomePage(page)
        .open()
        .open_product("Claw Hammer")
    )

    expect(product.name).to_have_text("Claw Hammer")

    product.add_to_cart(quantity=3)

    expect(product.cart_quantity).to_have_text("3")


@pytest.mark.regression
def test_product_add_to_cart_shows_success_message(page):
    """Goal: verify the success message after adding a product to the cart.
    Precondition: the product 'Claw Hammer' exists.
    Expected: the success message 'Product added to shopping cart' is displayed."""

    product = (
        HomePage(page)
        .open()
        .open_product("Claw Hammer")
    )

    product.add_to_cart()

    expect(product.toast).to_contain_text(
        "Product added to shopping cart"
    )
