
"""
Sprint 2 - Additional UI Tests.

Eight additional tests:
1. Search hammer products.
2. Product details are displayed.
3. Product quantity can be changed.
4. Price slider filters products by maximum price.
5. Cart displays the added product.
6. Authenticated account page is accessible.
7. Contact form fields are available.
8. Contact form can attach a TXT file.

Run:
    pytest tests/ui/test_sprint2.py -vv
"""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.account_page import AccountPage
from pages.contact_page import ContactPage


pytestmark = pytest.mark.ui


# ---------------------------------------------------------
# GROUP 1: PRODUCT SEARCH
# ---------------------------------------------------------

def test_ui_search_hammer_filters_results(page):
    """
    Goal:
        Verify that product search filters products by keyword.

    Precondition:
        The Toolshop homepage is accessible and the catalogue
        contains products matching "hammer".

    Expected:
        The search completion indicator is visible,
        the search caption contains "hammer",
        and every displayed product name contains "hammer".
    """

    home = HomePage(page).open().search("hammer")

    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("hammer")

    names = home.product_names.all_inner_texts()

    assert names, "Search returned no products"

    assert all(
        "hammer" in name.casefold()
        for name in names
    ), names


# ---------------------------------------------------------
# GROUP 2: PRODUCT DETAILS
# ---------------------------------------------------------

def test_ui_product_details_display_correct_information(page):
    """
    Goal:
        Verify that product details display correct information.

    Precondition:
        The Toolshop homepage is accessible and the product
        "Claw Hammer" exists in the catalogue.

    Expected:
        The product name, non-empty price,
        and enabled Add to Cart button are visible.
    """

    product = (
        HomePage(page)
        .open()
        .open_product("Claw Hammer")
    )

    expect(product.name).to_have_text("Claw Hammer")

    expect(product.unit_price).to_be_visible()

    assert product.unit_price.inner_text().strip(), (
        "Product price is empty"
    )

    expect(product.add_to_cart_button).to_be_visible()
    expect(product.add_to_cart_button).to_be_enabled()


def test_ui_product_quantity_can_be_changed(page):
    """
    Goal:
        Verify that the product quantity can be changed.

    Precondition:
        The Toolshop homepage is accessible and the product
        "Claw Hammer" exists with an accessible details page.

    Expected:
        The quantity field is visible,
        accepts the value 2,
        and retains the updated quantity.
    """

    product = (
        HomePage(page)
        .open()
        .open_product("Claw Hammer")
    )

    expect(product.quantity).to_be_visible()

    product.quantity.fill("2")

    expect(product.quantity).to_have_value("2")


# ---------------------------------------------------------
# GROUP 3: PRICE FILTER
# ---------------------------------------------------------

def test_ui_price_slider_filters_products_by_maximum_price(page):
    """
    Goal:
        Verify that the maximum price slider filters products correctly.

    Precondition:
        The initial product catalogue contains products
        with prices above $20.

    Expected:
        - Maximum price slider changes to 20.
        - Products exceeding $20 are excluded.
        - All displayed products have prices <= $20.
    """

    home = HomePage(page).open()

    # Wait for initial product list
    expect(home.product_names.first).to_be_visible(
        timeout=20000
    )

    # Capture initial product prices
    initial_prices = home.prices()

    assert initial_prices, "Initial product list is empty"

    # Ensure the test exercises actual price filtering
    target_price = 20

    assert any(
        price > target_price
        for price in initial_prices
    ), "Initial products do not exercise the price filter"

    # Set maximum price to $20
    home.set_max_price(target_price)

    # Verify slider value
    expect(home.price_slider_max).to_have_attribute(
        "aria-valuenow",
        str(target_price)
    )

    # Wait until the filtered products are displayed
    page.wait_for_function(
        """
        maxPrice => {
            const elements = [
                ...document.querySelectorAll(
                    '[data-test="product-price"]'
                )
            ];

            if (!elements.length) {
                return false;
            }

            const prices = elements.map(el =>
                Number(
                    el.textContent.replace('$', '').trim()
                )
            );

            return prices.every(
                price =>
                    Number.isFinite(price) &&
                    price <= maxPrice
            );
        }
        """,
        arg=target_price,
        timeout=15000
    )

    # Verify final product prices
    filtered_prices = home.prices()

    assert filtered_prices, "No filtered products found"

    assert all(
        price <= target_price
        for price in filtered_prices
    ), (
        f"Products exceed maximum price "
        f"${target_price}: {filtered_prices}"
    )


# ---------------------------------------------------------
# GROUP 4: SHOPPING CART
# ---------------------------------------------------------

def test_ui_cart_displays_added_product(page):
    """
    Goal:
        Verify that the shopping cart displays an added product.

    Precondition:
        The Toolshop homepage is accessible,
        the product "Claw Hammer" exists,
        and the product can be added to the cart.

    Expected:
        Adding quantity 2 displays a success message,
        updates the cart quantity to 2,
        and displays Claw Hammer and the cart total.
    """

    product = (
        HomePage(page)
        .open()
        .open_product("Claw Hammer")
    )

    product.add_to_cart(quantity=2)

    expect(product.toast).to_contain_text(
        "Product added to shopping cart"
    )

    expect(product.cart_quantity).to_have_text("2")

    cart = product.go_to_cart()

    expect(cart.product_titles).to_contain_text(
        "Claw Hammer"
    )

    expect(cart.total).to_be_visible()


# ---------------------------------------------------------
# GROUP 5: AUTHENTICATION AND ACCOUNT
# ---------------------------------------------------------

def test_ui_authenticated_user_can_open_account(logged_in_page):
    """
    Goal:
        Verify that an authenticated user can access the account page.

    Precondition:
        The logged_in_page fixture provides an authenticated session
        using the saved browser storage_state.

    Expected:
        The My account title and QA Bot user menu are visible.
    """

    account = AccountPage(logged_in_page).open()

    expect(account.title).to_have_text("My account")

    expect(account.nav_menu).to_contain_text("QA Bot")


# ---------------------------------------------------------
# GROUP 6: CONTACT FORM
# ---------------------------------------------------------

def test_ui_contact_form_fields_are_available(page):
    """
    Goal:
        Verify that all required contact form fields are available.

    Precondition:
        The Toolshop contact page is accessible
        and the contact form is available.

    Expected:
        First name, last name, email, subject, message,
        and submit button are visible.
        The tested input fields accept and retain entered values.
    """

    contact = ContactPage(page).open()

    # Verify form fields
    expect(contact.first_name).to_be_visible()
    expect(contact.last_name).to_be_visible()
    expect(contact.email).to_be_visible()
    expect(contact.subject).to_be_visible()
    expect(contact.message).to_be_visible()
    expect(contact.submit_button).to_be_visible()

    # Fill form fields
    contact.first_name.fill("Sprint")
    contact.last_name.fill("Tester")
    contact.email.fill("sprint2@example.com")
    contact.message.fill("Testing contact form in Sprint 2")

    # Verify entered values
    expect(contact.first_name).to_have_value("Sprint")
    expect(contact.last_name).to_have_value("Tester")
    expect(contact.email).to_have_value("sprint2@example.com")
    expect(contact.message).to_have_value(
        "Testing contact form in Sprint 2"
    )


# ---------------------------------------------------------
# GROUP 7: FILE UPLOAD
# ---------------------------------------------------------

@pytest.mark.regression
def test_ui_contact_form_can_attach_txt_file(page, tmp_path):
    """
    Goal:
        Verify that a TXT file can be attached to the contact form.

    Precondition:
        The Toolshop contact page is accessible,
        the form supports TXT file attachments,
        and the tmp_path fixture provides a temporary directory.

    Expected:
        The attachment input accepts the TXT file,
        exactly one file is selected,
        and the selected filename is "sample.txt".
    """

    contact = ContactPage(page).open()

    # Create a temporary TXT file
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "Toolshop upload test",
        encoding="utf-8"
    )

    # Verify supported file format
    expect(contact.attachment).to_have_attribute(
        "accept", ".txt"
    )

    # Attach the file using Page Object
    contact.attach(str(file_path))

    # Verify exactly one file was selected
    file_count = contact.attachment.evaluate(
        "(input) => input.files.length"
    )

    assert file_count == 1, (
        f"Expected 1 attached file, got {file_count}"
    )

    # Verify selected file name
    file_name = contact.attachment.evaluate(
        "(input) => input.files[0].name"
    )

    assert file_name == "sample.txt", (
        f"Unexpected attached file: {file_name}"
    )
