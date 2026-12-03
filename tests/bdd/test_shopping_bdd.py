
"""BDD - shopping workflow."""

import pytest

from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.home_page import HomePage


pytestmark = [
    pytest.mark.bdd,
    pytest.mark.ui,
    pytest.mark.regression,
]


scenarios("shopping.feature")


# GIVEN - OPEN HOME PAGE

@given(
    "I am on the home page",
    target_fixture="home"
)
def open_home_page(page):
    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    return home


# WHEN - SEARCH PRODUCT

@when(parsers.parse('I search for "{keyword}"'))
def search(home, keyword):
    home.search(keyword)

    expect(home.search_completed).to_be_visible()


# WHEN - OPEN PRODUCT

@when(
    parsers.parse('I open the product "{product}"'),
    target_fixture="product_page"
)
def open_product(home, product):
    return home.open_product(product)


# WHEN - ADD PRODUCT TO CART

@when(
    parsers.parse(
        "I add it to the cart with quantity {quantity:d}"
    ),
    target_fixture="shopping_context"
)
def add_product_to_cart(product_page, quantity):
    unit_price = product_page.price()

    product_page.add_to_cart(quantity)

    expect(product_page.toast).to_contain_text(
        "Product added to shopping cart"
    )

    expect(product_page.cart_quantity).to_have_text(
        str(quantity)
    )

    return {
        "product_page": product_page,
        "unit_price": unit_price,
        "quantity": quantity,
    }


# WHEN - OPEN CART

@when(
    "I open the cart",
    target_fixture="cart_context"
)
def open_cart(shopping_context):
    cart = shopping_context["product_page"].go_to_cart()

    expect(cart.product_titles.first).to_be_visible()

    return {
        "cart": cart,
        "unit_price": shopping_context["unit_price"],
        "quantity": shopping_context["quantity"],
    }


# THEN - VERIFY PRODUCT

@then(parsers.parse('the cart contains "{product}"'))
def verify_cart_product(cart_context, product):
    cart = cart_context["cart"]

    expect(cart.product_titles).to_contain_text(product)


# THEN - VERIFY LINE PRICE

@then(
    parsers.parse(
        "the line price equals the unit price times {quantity:d}"
    )
)
def verify_line_price(cart_context, quantity):
    cart = cart_context["cart"]

    expect(cart.line_prices.first).to_be_visible()

    actual_prices = cart.line_totals()

    assert actual_prices, "Cart has no product line"

    expected_price = cart_context["unit_price"] * quantity

    assert actual_prices[0] == pytest.approx(
        expected_price,
        abs=0.01
    ), (
        f"Expected line price {expected_price:.2f}, "
        f"got {actual_prices[0]:.2f}"
    )


# THEN - VERIFY CART TOTAL

@then("the cart total equals the sum of the line prices")
def verify_cart_total(cart_context):
    cart = cart_context["cart"]

    expect(cart.total).to_be_visible()

    line_prices = cart.line_totals()

    assert line_prices, "Cart has no line prices"

    expected_total = sum(line_prices)

    actual_total = cart.total_value()

    assert actual_total == pytest.approx(
        expected_total,
        abs=0.01
    ), (
        f"Expected cart total {expected_total:.2f}, "
        f"got {actual_total:.2f}"
    )
