
"""UI - additional regression tests for Sprint 3."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = [
    pytest.mark.ui,
    pytest.mark.regression,
]


# ==========================================================
# TEST 1 - FOOTER GITHUB LINK
# ==========================================================

def test_ui_footer_github_link_opens_in_new_tab(
    page,
    footer_github_url
):
    """
    Goal:
        Verify that the GitHub footer link opens correctly
        in a new browser tab.

    Precondition:
        The Toolshop homepage is accessible.
        The footer_github_url fixture provides the expected
        GitHub destination URL.

    Expected:
        The GitHub footer link is visible.
        Its target attribute is "_blank".
        Its href matches the expected GitHub URL.
        Clicking the link opens a new tab with the correct URL.
        The original Toolshop page remains accessible.
    """

    home = HomePage(page).open()

    expect(home.footer_github).to_be_visible()

    expect(home.footer_github).to_have_attribute(
        "target", "_blank"
    )

    expect(home.footer_github).to_have_attribute(
        "href",
        footer_github_url
    )

    github_page = home.open_github_in_new_tab()

    try:
        expect(github_page).to_have_url(
            footer_github_url
        )

        expect(home.product_names.first).to_be_visible()

    finally:
        github_page.close()


# ==========================================================
# TEST 2 - CATEGORY FILTER
# ==========================================================

def test_ui_category_filter_displays_matching_products(page):
    """
    Goal:
        Verify that the Hammer category filter displays
        only products belonging to the selected category.

    Precondition:
        The Toolshop homepage is accessible.
        The product catalogue is loaded and contains
        products belonging to the Hammer category.

    Expected:
        The Hammer checkbox is visible and becomes checked.
        The filter completion indicator is visible.
        The displayed product list changes after filtering.
        The resulting product list is non-empty.
        Every displayed product name contains "hammer".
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

    expect(
        home.filter_completed
    ).to_be_visible(timeout=15000)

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


# ==========================================================
# TEST 3 - PAGINATION
# ==========================================================

def test_ui_pagination_next_displays_next_page(page):
    """
    Goal:
        Verify that pagination correctly navigates
        from the first product page to the second page.

    Precondition:
        The Toolshop homepage is accessible.
        The product catalogue contains more than one page.
        The initial product list and pagination controls
        are loaded.

    Expected:
        Page 1 is initially active.
        The Next button is enabled.
        Clicking Next navigates to page 2.
        Page 2 becomes active.
        The displayed product list differs from page 1.
        The Next button remains enabled.
    """

    home = HomePage(page).open()

    # ------------------------------------------------------
    # STEP 1 - VERIFY INITIAL PAGE
    # ------------------------------------------------------

    expect(
        home.product_names.first
    ).to_be_visible(timeout=20000)

    page1_names = [
        name.strip()
        for name in home.product_names.all_inner_texts()
    ]

    assert page1_names, "Page 1 contains no products"

    # Verify page 1 is active
    expect(
        home.pagination_page_1
    ).to_have_attribute(
        "class", "page-item active"
    )

    # Verify Next button is enabled
    expect(
        home.pagination_next
    ).to_be_enabled()

    # ------------------------------------------------------
    # STEP 2 - NAVIGATE TO PAGE 2
    # ------------------------------------------------------

    home.go_to_next_page()

    # ------------------------------------------------------
    # STEP 3 - VERIFY PAGE 2 IS ACTIVE
    # ------------------------------------------------------

    expect(
        home.pagination_page_2
    ).to_have_attribute(
        "class", "page-item active",
        timeout=20000
    )

    # ------------------------------------------------------
    # STEP 4 - VERIFY PRODUCT LIST CHANGED
    # ------------------------------------------------------

    expect(
        home.product_names
    ).not_to_have_text(
        page1_names,
        timeout=20000
    )

    page2_names = [
        name.strip()
        for name in home.product_names.all_inner_texts()
    ]

    assert page2_names, "Page 2 contains no products"

    assert page2_names != page1_names, (
        "Pagination did not change the product list"
    )

    # ------------------------------------------------------
    # STEP 5 - VERIFY NEXT BUTTON
    # ------------------------------------------------------

    expect(
        home.pagination_next
    ).to_be_enabled()
