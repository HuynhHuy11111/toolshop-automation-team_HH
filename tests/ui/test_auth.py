
"""UI - authentication tests."""

import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_login_unknown_email_shows_invalid_credentials(page):
    """Goal: verify login rejects an unknown email.
    Precondition: use an email address that does not exist.
    Expected: the error message appears and the URL remains on /auth/login."""

    login = LoginPage(page).open().login(
        "nobody-here@example.com",
        "Wrong-Password-123"
    )

    expect(login.error).to_contain_text(
        "Invalid email or password"
    )

    expect(page).to_have_url(
        re.compile(r"/auth/login$")
    )


@pytest.mark.regression
def test_login_empty_form_shows_required_errors(page):
    """Goal: verify required-field validation on the login form.
    Precondition: the login form is opened with email and password empty.
    Expected: email and password required errors are displayed."""

    login = LoginPage(page).open().login("", "")

    expect(login.email_error).to_be_visible()

    expect(login.password_error).to_be_visible()
