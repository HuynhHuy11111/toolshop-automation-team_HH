"""
AI GENERATED ORIGINAL VERSION
Feature: Verify shopping cart total.

Original AI draft before human review.
This file is preserved as evidence and is not collected by pytest.
"""

import pytest
from playwright.sync_api import expect


def verify_cart_total(cart_context):

    cart = cart_context["cart"]

    # Wait for cart total
    expect(cart.total).to_be_visible()

    # Read line prices from the cart
    line_prices = cart.line_totals()

    assert line_prices, "Cart has no product lines"

    # Calculate expected total
    expected_total = sum(line_prices)

    # Read actual cart total
    actual_total = cart.total_value()

    assert actual_total == pytest.approx(
        expected_total,
        abs=0.01
    )
