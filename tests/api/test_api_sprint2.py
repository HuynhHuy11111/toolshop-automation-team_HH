
"""
Sprint 2 - API Testing and Parametrize.

Requirements:
- At least 5 API tests.
- At least 2 HTTP methods.
- Test HTTP 4xx.
- Validate JSON structure.
- Test Bearer Token.
- Two parametrized test functions.
- One parametrized test reads data from JSON.

Run:
    pytest tests/api/test_api_sprint2.py -vv
"""

import json
from pathlib import Path

import pytest

from conftest import new_email, register_user, strong_password


pytestmark = pytest.mark.api


# ---------------------------------------------------------
# LOAD TEST DATA FROM JSON
# ---------------------------------------------------------

DATA_FILE = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "search_cases.json"
)

SEARCH_CASES = json.loads(
    DATA_FILE.read_text(encoding="utf-8")
)


# ---------------------------------------------------------
# TEST 1: GET API STATUS
# ---------------------------------------------------------

def test_api_status_returns_200(api):
    """
    Goal:
        Verify that the Toolshop API status endpoint
        is available and returns the expected application information.

    Precondition:
        The API fixture is configured with a reachable
        Toolshop API base URL.

    Expected:
        GET /status returns HTTP 200.
        The response contains the app_name field
        with the value "Toolshop".
    """

    response = api.get("/status")

    assert response.status == 200, response.text()

    body = response.json()

    assert body["app_name"] == "Toolshop"


# ---------------------------------------------------------
# TEST 2: GET PRODUCTS - JSON STRUCTURE
# ---------------------------------------------------------

def test_api_products_returns_valid_json_structure(api):
    """
    Goal:
        Verify that the products API returns valid JSON
        with the expected pagination and product structure.

    Precondition:
        The Toolshop API is reachable.
        The product catalogue contains at least one product.

    Expected:
        GET /products returns HTTP 200.
        All required pagination fields are present.
        The product data is a non-empty list.
        The per_page field is a positive integer.
        The number of returned products does not exceed per_page.
        Every product has a valid ID, non-empty name,
        and positive numeric price.
    """

    response = api.get("/products")

    assert response.status == 200, response.text()

    body = response.json()

    required_keys = {
        "current_page",
        "data",
        "per_page",
        "total",
        "last_page"
    }

    assert required_keys.issubset(body.keys())

    products = body["data"]

    assert isinstance(products, list)
    assert len(products) > 0

    per_page = body["per_page"]

    assert isinstance(per_page, int)
    assert per_page > 0
    assert len(products) <= per_page

    for product in products:

        assert product.get("id") is not None

        assert isinstance(product.get("name"), str)
        assert product["name"].strip() != ""

        assert isinstance(product.get("price"), (int, float))
        assert product["price"] > 0


# ---------------------------------------------------------
# TEST 3: POST REGISTER - PASSWORD SECURITY
# ---------------------------------------------------------

def test_api_register_does_not_expose_password(api):
    """
    Goal:
        Verify that user registration does not expose
        the user's password in the API response.

    Precondition:
        The Toolshop API is reachable.
        A unique email is generated using new_email().
        A strong password is generated using strong_password().

    Expected:
        The registration request returns HTTP 201.
        The response contains valid JSON.
        The response JSON does not contain a password field.
    """

    email = new_email()
    password = strong_password()

    response = register_user(api, email, password)

    assert response.status == 201, response.text()

    body = response.json()

    assert "password" not in body


# ---------------------------------------------------------
# TEST 4: PARAMETRIZE - HTTP 401 AND 404
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "endpoint, expected_status",
    [
        pytest.param(
            "/users/me",
            401,
            id="unauthorized-user"
        ),
        pytest.param(
            "/products/does-not-exist",
            404,
            id="missing-product"
        ),
    ]
)
def test_api_error_responses(api, endpoint, expected_status):
    """
    Goal:
        Verify that the API returns the correct HTTP 4xx
        status codes for unauthorized and missing resources.

    Precondition:
        The Toolshop API is reachable.
        No authentication token is supplied.
        The test uses parametrized endpoints and their
        corresponding expected HTTP status codes.

    Expected:
        GET /users/me returns HTTP 401.
        GET /products/does-not-exist returns HTTP 404.
        Each response matches its expected status code.
    """

    response = api.get(endpoint)

    assert response.status == expected_status, response.text()


# ---------------------------------------------------------
# TEST 5: BEARER TOKEN AUTHENTICATION
# ---------------------------------------------------------

def test_api_authenticated_user_can_access_profile(
    api,
    auth_headers,
    test_user
):
    """
    Goal:
        Verify that an authenticated user can access
        their personal profile through the Toolshop API.

    Precondition:
        The Toolshop API is reachable.
        The test_user fixture provides a registered test account.
        The auth_headers fixture provides a valid Bearer token
        for that account.

    Expected:
        GET /users/me returns HTTP 200.
        The response contains the authenticated user's profile.
        The email in the response matches test_user["email"].
    """

    response = api.get(
        "/users/me",
        headers=auth_headers
    )

    assert response.status == 200, response.text()

    body = response.json()

    assert body["email"] == test_user["email"]


# ---------------------------------------------------------
# TEST 6: PARAMETRIZE - READ SEARCH DATA FROM JSON
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "case",
    SEARCH_CASES,
    ids=[case["keyword"] for case in SEARCH_CASES]
)
def test_api_search_returns_matching_products(api, case):
    """
    Goal:
        Verify that product search returns products
        matching the configured search keywords.

    Precondition:
        The Toolshop API is reachable.
        Search test cases are loaded from
        data/search_cases.json.
        Each test case contains a keyword and the expected
        matching text.

    Expected:
        Every search request returns HTTP 200.
        The response contains a valid product list,
        supporting both list and paginated JSON structures.
        The returned product list is non-empty.
        Every product name contains the expected matching text
        defined in its corresponding JSON test case.
    """

    response = api.get(
        "/products/search",
        params={"q": case["keyword"]}
    )

    assert response.status == 200, response.text()

    body = response.json()

    # Support both list and paginated JSON responses.
    if isinstance(body, dict):
        products = body.get("data", body.get("products"))
    else:
        products = body

    assert isinstance(products, list), (
        f"Unexpected response structure: {body}"
    )

    assert len(products) > 0, (
        f"No products found for: {case['keyword']}"
    )

    for product in products:

        name = product.get("name", "")

        assert isinstance(name, str)

        assert case["must_contain"].casefold() in name.casefold(), (
            f"Product '{name}' does not contain "
            f"'{case['must_contain']}'"
        )
