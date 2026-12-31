def test_home_page_is_served(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert 'id="shorten-form"' in response.text


def test_stylesheet_is_served(client):
    response = client.get("/static/style.css")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/css")


def test_missing_static_file_returns_404(client):
    assert client.get("/static/missing.css").status_code == 404


def test_script_is_linked_and_served(client):
    assert 'src="/static/script.js"' in client.get("/").text

    response = client.get("/static/script.js")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/javascript")
