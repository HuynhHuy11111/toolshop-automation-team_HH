
"""UI - product listing, search, sorting and pagination."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_search_keyword_shows_only_matching_products(page):
    """Goal: verify product search filters the product grid.
    Precondition: the Toolshop homepage is accessible.
    Expected: every displayed product name contains the searched keyword."""

    home = HomePage(page).open().search("pliers")

    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")

    names = home.product_names.all_inner_texts()

    assert names, "Search returned no products"

    assert all(
        "pliers" in name.casefold()
        for name in names
    ), names


@pytest.mark.regression
def test_search_unknown_keyword_shows_no_results_message(page):
    """Goal: verify searching for an unknown product displays the empty state.
    Precondition: the Toolshop homepage is accessible.
    Expected: the no-results message is visible and no product cards are displayed."""

    home = HomePage(page).open().search(
        "no-such-product-xyz"
    )

    expect(home.search_completed).to_be_visible()

    expect(home.no_results).to_be_visible()

    expect(home.no_results).to_contain_text(
        "There are no products found."
    )

    expect(home.product_names).to_have_count(0)



@pytest.mark.parametrize(
    "sort_value, reverse",
    [
        ("price,asc", False),
        ("price,desc", True),
    ],
    ids=["price-ascending", "price-descending"],
)
@pytest.mark.regression
def test_sort_by_price_orders_products(page, sort_value, reverse):
    """Goal: verify products can be sorted by price.
    Precondition: the homepage contains products.
    Expected: ascending or descending sorting matches the selected option."""

    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    home.sort_by(sort_value)

    expect(home.sorting_completed).to_be_visible()

    prices = home.prices()

    assert prices, "No products displayed after sorting"

    expected_prices = sorted(prices, reverse=reverse)

    assert prices == expected_prices, (
        f"Sorting failed for {sort_value}. "
        f"Actual: {prices}, expected: {expected_prices}"
    )



@pytest.mark.regression
def test_catalogue_larger_than_one_page_shows_next_page_button(page):
    """Goal: verify the product catalogue supports pagination.
    Precondition: the homepage contains products across multiple pages.
    Expected: product cards are displayed and the Next page button is visible and enabled."""

    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    assert home.product_names.count() > 0, (
        "Product catalogue is empty"
    )

    expect(home.pagination_next).to_be_visible()

    expect(home.pagination_next).to_be_enabled()
