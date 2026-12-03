
"""API - product endpoints and error handling."""

import pytest
import json
from pathlib import Path

pytestmark = [pytest.mark.api, pytest.mark.regression]
KEYWORDS = json.loads(
    (
        Path(__file__).parents[2]
        / "data"
        / "search_keywords.json"
    ).read_text()
)

@pytest.mark.parametrize(
    "endpoint, expected_status",
    [
        ("/users/me", 401),
        ("/products/does-not-exist", 404),
    ],
    ids=["unauthorized-user", "missing-product"],
)
def test_protected_or_missing_resource_returns_4xx(
    api,
    endpoint,
    expected_status,
):
    """Goal: verify protected and missing resources return client errors.
    Precondition: no authentication token is provided.
    Expected: GET /users/me returns 401 and GET missing product returns 404."""

    response = api.get(endpoint)

    assert response.status == expected_status, (
        f"GET {endpoint}: expected HTTP {expected_status}, "
        f"got HTTP {response.status}. "
        f"Response: {response.text()}"
    )

@pytest.mark.parametrize(
    "case",
    KEYWORDS,
    ids=[c["keyword"] for c in KEYWORDS],
)
def test_search_api_returns_only_matching_names(api, case):
    """Goal: GET /products/search filters by name.
    Precondition: none.
    Expected: at least one result and every name contains the keyword.
    Extra: add saw and wrench to data/search_keywords.json - no code change needed."""

    response = api.get(
        "/products/search",
        params={"q": case["keyword"]}
    )

    assert response.status == 200, response.text()

    names = [
        product["name"]
        for product in response.json()["data"]
    ]

    assert names, f"no results for {case['keyword']}"

    assert all(
        case["must_contain"] in name.lower()
        for name in names
    ), names

@pytest.mark.smoke
def test_status_endpoint_returns_toolshop(api):
    """Goal: API is alive.
    Precondition: none.
    Expected: 200 and app_name Toolshop."""

    response = api.get("/status")

    assert response.status == 200, response.text()

    assert response.json()["app_name"] == "Toolshop"


def test_products_first_page_has_pagination_and_product_shape(api):
    """Goal: verify the contract of GET /products.
    Precondition: none.
    Expected: pagination keys exist and every product has valid fields."""

    response = api.get("/products", params={"page": 1})

    assert response.status == 200, response.text()

    body = response.json()

    for key in (
        "current_page",
        "data",
        "per_page",
        "total",
        "last_page"
    ):
        assert key in body, f"missing key {key}"

    assert 0 < len(body["data"]) <= body["per_page"]

    for product in body["data"]:
        assert isinstance(product["id"], (str, int))

        assert (
            isinstance(product["name"], str)
            and product["name"].strip()
        )

        assert (
            isinstance(product["price"], (int, float))
            and product["price"] > 0
        )
