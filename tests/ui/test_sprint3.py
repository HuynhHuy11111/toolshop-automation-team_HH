
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.ui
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

    # Verify GitHub link is visible
    expect(home.footer_github).to_be_visible()

    # Verify link opens in a new tab
    expect(home.footer_github).to_have_attribute(
        "target", "_blank"
    )

    # Verify destination URL
    expect(home.footer_github).to_have_attribute(
        "href",
        "https://github.com/testsmith-io/practice-software-testing"
    )

    # Open GitHub in a new tab
    github_page = home.open_github_in_new_tab()

    # Verify new tab URL
    expect(github_page).to_have_url(
        "https://github.com/testsmith-io/practice-software-testing"
    )

    github_page.close()
