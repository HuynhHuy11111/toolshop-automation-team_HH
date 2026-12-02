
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
        # PRICE RANGE SLIDER
        # ==========================================
        self.price_slider_min = page.get_by_role("slider").nth(0)
        self.price_slider_max = page.get_by_role("slider").nth(1)

        # ==========================================
        # FOOTER GITHUB LINK
        # ==========================================
        self.footer_github = page.locator("footer").get_by_role(
            "link",
            name=re.compile(r"^GitHub")
        )

    # ==============================================
    # OPEN HOME PAGE
    # ==============================================
    def open(self):
        """Wait until the initial product list API response arrives.

        Prevents the initial product list from overwriting
        search results due to asynchronous loading.
        """

        with self.page.expect_response(
            lambda r: PRODUCT_LIST.search(r.url) is not None
        ):
            super().open()

        return self

    # ==============================================
    # PRODUCT SEARCH
    # ==============================================
    def search(self, keyword: str):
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
    # SET MAXIMUM PRODUCT PRICE
    # ==============================================
    def set_max_price(self, value: int):
        """Change the maximum price using the ngx-slider.

        Uses keyboard navigation to update the maximum
        price and trigger the product filtering.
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
            slider.press(key)

        return self

    # ==============================================
    # OPEN GITHUB IN NEW TAB
    # ==============================================
    def open_github_in_new_tab(self):
        """Open the footer GitHub link in a new browser tab."""

        with self.page.expect_popup() as popup_info:
            self.footer_github.click()

        return popup_info.value
