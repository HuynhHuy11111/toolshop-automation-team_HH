
"""UI - network interception and mocking (spec 3.6)."""

import json
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import PRODUCT_LIST, HomePage


EMPTY_PAGE = {
    "current_page": 1,
    "data": [],
    "from": None,
    "last_page": 1,
    "per_page": 9,
    "to": None,
    "total": 0,
}


pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_home_without_images_still_lists_products(page):
    """Goal: the page works without images.
    Precondition: none.
    Expected: product names visible AND at least one image request was aborted (prove the route ran)."""

    blocked_images = []

    image_pattern = re.compile(
        r"\.(?:png|jpe?g|webp|avif|svg)(?:\?.*)?$",
        re.IGNORECASE,
    )

    def block_image(route):
        blocked_images.append(route.request.url)
        route.abort()

    page.route(image_pattern, block_image)

    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    assert len(blocked_images) > 0, (
        "No image requests were intercepted!"
    )


def test_home_with_empty_product_list_shows_no_results(page):
    """Goal: verify the empty state of the product grid.
    Precondition: the product-list API is mocked with EMPTY_PAGE.
    Expected: 'There are no products found.' and zero product cards."""

    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(EMPTY_PAGE),
        ),
    )

    home = HomePage(page).open()

    expect(home.no_results).to_be_visible()

    expect(home.no_results).to_contain_text(
        "There are no products found."
    )

    expect(home.product_names).to_have_count(0)


def test_home_when_product_api_fails_page_stays_usable(page):
    """Goal: verify the homepage remains usable when the product API fails.
    Precondition: the product-list API returns HTTP 500.
    Expected: zero product cards and the search box remains editable."""

    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=500,
            content_type="application/json",
            body=json.dumps({"message": "Internal Server Error"}),
        ),
    )

    home = HomePage(page).open()

    expect(home.product_names).to_have_count(0)

    expect(home.search_box).to_be_editable()
