
import re

from pages.base_page import BasePage


# PROD loads the grid with "QUERY /products",
# BUGGY with "GET /products?...". Not /products/search.
PRODUCT_LIST = re.compile(r"/products(\?.*)?$")


class HomePage(BasePage):
    path = "/"

    def __init__(self, page):
        super().__init__(page)

        # ==========================================
        # PRODUCT SEARCH
        # ==========================================
        self.search_box = page.get_by_test_id("search-query")
        self.search_result_count = page.get_by_test_id(
            "search-result-count"
        )
        self.search_button = page.get_by_test_id("search-submit")
        self.search_caption = page.get_by_test_id("search-caption")
        self.search_completed = page.get_by_test_id(
            "search_completed"
        )

        # Header navigation (spec 3.2)
        self.nav_contact = page.get_by_role(
            "link",
            name="Contact",
            exact=True
        )

        # ==========================================
        # PRODUCT LIST
        # ==========================================
        self.product_names = page.get_by_test_id("product-name")
        self.no_results = page.get_by_test_id("no-results")
        self.product_prices = page.get_by_test_id("product-price")

        # ==========================================
        # PRODUCT SORTING
        # ==========================================
        self.sort_select = page.get_by_test_id("sort")
        self.sorting_completed = page.get_by_test_id(
            "sorting_completed"
        )

        # ==========================================
        # PRODUCT FILTERS
        # ==========================================
        self.category_filters = page.locator(
            'input[name="category_id"]'
        )
        self.filter_completed = page.get_by_test_id("filter_completed")
        self.hammer_filter = page.get_by_label(
            "Hammer",
           exact=True
        )
        # ==========================================
        # PRICE RANGE SLIDER
        # ==========================================
        self.price_slider_min = page.get_by_role("slider").nth(0)
        self.price_slider_max = page.get_by_role("slider").nth(1)

                # ==========================================
        # PAGINATION
        # ==========================================
        self.pagination_next = page.locator(
            '[data-test="pagination-next"], '
            'nav[aria-label="Pagination"] li.pagination-next a'
        )

        self.pagination_page_1 = page.locator(
            '[aria-label="Page-1"]'
        ).locator("xpath=..")

        self.pagination_page_2 = page.locator(
            '[aria-label="Page-2"]'
        ).locator("xpath=..")
        # ==========================================
        # FOOTER GITHUB LINK
        # ==========================================
        # Use role because the CI Docker version does not have
        # a data-test attribute on the GitHub footer link.
        self.footer_github = page.get_by_role(
            "link",
            name=re.compile(r"^GitHub")
        )

    # ==============================================
    # OPEN HOME PAGE
    # ==============================================
    def open(self):
        """Wait until the initial product list API response arrives."""

        with self.page.expect_response(
            lambda r: PRODUCT_LIST.search(r.url) is not None
        ):
            super().open()

        return self

    # ==============================================
    # PRODUCT SEARCH
    # ==============================================
    def search(self, keyword: str):
        """Search products by keyword."""

        self.search_box.fill(keyword)
        self.search_button.click()

        return self

    # ==============================================
    # PRODUCT SORTING
    # ==============================================
    def sort_by(self, value: str):
        """Supported values:
        name,asc | name,desc | price,asc | price,desc
        """

        self.sort_select.select_option(value)

        return self

    # ==============================================
    # FILTER PRODUCTS BY CATEGORY
    # ==============================================
    def filter_by_category(self, category: str):
        """Tick a category checkbox in the sidebar, e.g. "Hammer"."""

        self.page.get_by_label(category, exact=True).check()

        return self

    # ==============================================
    # PRODUCT CARD
    # ==============================================
    def product_card(self, name: str):
        """Find an exact product name."""

        return self.product_names.filter(
            has_text=re.compile(
                rf"^\s*{re.escape(name)}\s*$"
            )
        )

    # ==============================================
    # OPEN PRODUCT DETAILS
    # ==============================================
    def open_product(self, name: str):
        from pages.product_page import ProductPage

        self.product_card(name).first.click()

        return ProductPage(self.page)

    # ==============================================
    # GET PRODUCT PRICES
    # ==============================================
    def prices(self) -> list[float]:
        """Return all displayed product prices."""

        return [
            float(price.replace("$", "").strip())
            for price in self.product_prices.all_inner_texts()
        ]

    # ==============================================
    # LOWER MAXIMUM PRODUCT PRICE
    # ==============================================
    def lower_max_price(self, presses: int) -> list[str]:
        """Press PageDown on the right slider handle (each press = 20 dollars).

        Every press reloads the product list. Returns the product names of the last response,
        so the test can wait for the grid to show exactly those products.
        """

        self.price_slider_max.focus()

        for _ in range(presses):
            with self.page.expect_response(
                lambda r: PRODUCT_LIST.search(r.url) is not None
            ) as last:
                self.page.keyboard.press("PageDown")

        return [p["name"] for p in last.value.json()["data"]]

    # ==============================================
    # SET MAXIMUM PRODUCT PRICE
    # ==============================================
    def set_max_price(self, value: int):
        """Set maximum price using ArrowLeft/ArrowRight.

        Each arrow press changes the slider by one unit.
        """

        slider = self.price_slider_max

        current = int(
            slider.get_attribute("aria-valuenow")
        )

        minimum = int(
            slider.get_attribute("aria-valuemin")
        )

        maximum = int(
            slider.get_attribute("aria-valuemax")
        )

        if not minimum <= value <= maximum:
            raise ValueError(
                f"Price must be between {minimum} and {maximum}"
            )

        if current == value:
            return self

        key = (
            "ArrowLeft"
            if value < current
            else "ArrowRight"
        )

        slider.focus()

        for _ in range(abs(current - value)):
           with self.page.expect_response(
             lambda r: PRODUCT_LIST.search(r.url) is not None,
             timeout=15000
            ):
             slider.press(key)
        return self

    # ==============================================
    # GO TO NEXT PAGE
    # ==============================================
    def go_to_next_page(self):
        """Navigate to the next product page."""

        self.pagination_next.click()

        return self

    # ==============================================
    # OPEN GITHUB IN NEW TAB
    # ==============================================
    def open_github_in_new_tab(self):
        """Click the GitHub link in the footer and return the new tab (a Playwright Page)."""

        with self.page.context.expect_page() as new_tab:
            self.footer_github.click()

        return new_tab.value
