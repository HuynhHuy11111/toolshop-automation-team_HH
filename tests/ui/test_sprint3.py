
"""UI - additional regression tests for Sprint 3."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_ui_footer_github_link_opens_in_new_tab(page):
    """
    Goal:
        Verify GitHub footer link opens in a new tab.

    Expected:
        - GitHub link is visible.
        - Link target is _blank.
        - Correct GitHub URL is opened in a new tab.
    """

    home = HomePage(page).open()

    expect(home.footer_github).to_be_visible()

    expect(home.footer_github).to_have_attribute(
        "target", "_blank"
    )

    expect(home.footer_github).to_have_attribute(
        "href",
        "https://github.com/testsmith-io/practice-software-testing"
    )

    github_page = home.open_github_in_new_tab()

    expect(github_page).to_have_url(
        "https://github.com/testsmith-io/practice-software-testing"
    )

    expect(home.product_names.first).to_be_visible()

    github_page.close()


def test_ui_category_filter_displays_matching_products(page):
    """
    Goal:
        Verify category filter displays matching products.

    Expected:
        - Hammer checkbox is visible.
        - Hammer checkbox becomes checked.
        - Product list changes after filtering.
        - All displayed products belong to Hammer category.
    """

    home = HomePage(page).open()

    expect(
        home.product_names.first
    ).to_be_visible(timeout=20000)

    initial_names = [
        name.strip()
        for name in home.product_names.all_inner_texts()
    ]

    assert initial_names, "Initial product list is empty"

    expect(home.hammer_filter).to_be_visible()

    home.filter_by_category("Hammer")

    expect(home.hammer_filter).to_be_checked()

    expect(home.filter_completed).to_be_visible(
        timeout=15000
    )

    displayed_names = [
        name.strip()
        for name in home.product_names.all_inner_texts()
    ]

    assert displayed_names, "No Hammer products displayed"

    assert displayed_names != initial_names, (
        "Product list did not change after category filtering"
    )

    non_matching = [
        name
        for name in displayed_names
        if "hammer" not in name.casefold()
    ]

    assert not non_matching, (
        f"Non-Hammer products found: {non_matching}"
    )


def test_ui_pagination_next_displays_next_page(page):
    """
    Goal:
        Verify pagination navigates to the next page.

    Expected:
        - Page 1 is initially active.
        - Next button is enabled.
        - Clicking Next displays different products.
        - Page 2 becomes active.
        - Next button remains enabled.
    """

    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    page1_names = home.product_names.all_inner_texts()

    assert page1_names, "Page 1 contains no products"

    expect(
        home.pagination_page_1
    ).to_have_attribute("class", "page-item active")

    expect(home.pagination_next).to_be_enabled()

    home.go_to_next_page()

    expect(
        home.pagination_page_2
    ).to_have_attribute("class", "page-item active")

    expect(home.product_names).not_to_have_text(
        page1_names
    )

    page2_names = home.product_names.all_inner_texts()

    assert page2_names, "Page 2 contains no products"

    assert page2_names != page1_names, (
        "Pagination did not change the product list"
    )

    expect(home.pagination_next).to_be_enabled()
