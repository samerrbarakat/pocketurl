import pytest


def test_new_url_returns_201_and_the_short_link(client):
    response = client.post("/api/links", json={"url": "https://Example.com"})

    assert response.status_code == 201
    data = response.json()
    assert data["url"] == "https://example.com/"
    assert data["short_url"] == f"http://localhost:8000/{data['code']}"


def test_same_url_returns_200_and_the_same_link(client):
    first = client.post("/api/links", json={"url": "https://example.com"})
    second = client.post("/api/links", json={"url": "https://example.com/"})

    assert second.status_code == 200
    assert second.json() == first.json()


def test_invalid_url_returns_422_with_the_reason(client):
    response = client.post("/api/links", json={"url": "example.com"})

    assert response.status_code == 422
    assert response.json() == {"detail": "The URL must start with http:// or https://."}


@pytest.mark.parametrize("body", [{}, {"url": None}, {"url": 123}])
def test_missing_or_wrong_type_returns_422(client, body):
    assert client.post("/api/links", json=body).status_code == 422


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com/",
        "https://example.com/About/?a=1&b=two%20words#part",
        "https://example.com/%C3%A9",
    ],
)
def test_short_link_redirects_to_the_original_url(client, url):
    code = client.post("/api/links", json={"url": url}).json()["code"]

    response = client.get(f"/{code}", follow_redirects=False)

    assert response.status_code == 302
    assert response.headers["location"] == url


def test_unknown_short_link_returns_404(client):
    response = client.get("/zzzzzz", follow_redirects=False)

    assert response.status_code == 404
    assert response.json() == {"detail": "Short link not found."}


def test_docs_page_is_not_treated_as_a_short_link(client):
    assert client.get("/docs").status_code == 200
