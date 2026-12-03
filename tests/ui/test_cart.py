
"""UI - cart tests (spec 3.2)."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Goal: verify that the cart calculates each line price correctly.
    Precondition: the product "Combination Pliers" is available.
    Expected: when quantity is 2, line price equals unit price multiplied by 2."""

    product = (
        HomePage(page)
        .open()
        .open_product("Combination Pliers")
    )

    unit_price = product.price()

    product.add_to_cart(quantity=2)

    expect(product.cart_quantity).to_have_text("2")

    cart = product.go_to_cart()

    expect(cart.product_titles).to_contain_text(
        "Combination Pliers"
    )

    line_totals = cart.line_totals()

    assert line_totals == pytest.approx(
        [unit_price * 2],
        abs=0.01
    ), (
        f"Unit price: {unit_price}, "
        f"expected line price: {unit_price * 2}, "
        f"actual line prices: {line_totals}"
    )


@pytest.mark.regression
def test_cart_continue_shopping_returns_to_product_list(page):
    """Goal: the shopper can go back to the shop from the cart.
    Precondition: one product in the cart.
    Expected: after "Continue Shopping" the product grid is visible again."""

    product = (
        HomePage(page)
        .open()
        .open_product("Hammer")
        .add_to_cart()
    )

    expect(product.cart_quantity).to_have_text("1")

    cart = product.go_to_cart()

    expect(cart.product_titles.first).to_have_text("Hammer")

    cart.continue_shopping.click()

    expect(HomePage(page).product_names.first).to_be_visible()
