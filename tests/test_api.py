import re


def _extract_code(short_url: str) -> str:
    return short_url.rstrip("/").rsplit("/", 1)[-1]


def test_home_page_renders_form(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert 'data-testid="shorten-form"' in resp.text


def test_shorten_then_redirect_round_trip(client):
    resp = client.post("/shorten", data={"long_url": "https://example.com/a"})
    assert resp.status_code == 200
    assert 'data-testid="short-url-output"' in resp.text

    match = re.search(r'value="([^"]+)"', resp.text)
    assert match
    code = _extract_code(match.group(1))

    redirect = client.get(f"/{code}")
    assert redirect.status_code == 302
    assert redirect.headers["location"] == "https://example.com/a"


def test_shorten_rejects_invalid_url(client):
    resp = client.post("/shorten", data={"long_url": "ftp://example.com"})
    assert resp.status_code == 400
    assert 'data-testid="error-message"' in resp.text


def test_unknown_code_returns_404(client):
    resp = client.get("/doesnotexist")
    assert resp.status_code == 404
    assert 'data-testid="not-found"' in resp.text


def test_duplicate_url_returns_same_code(client):
    r1 = client.post("/shorten", data={"long_url": "https://example.com/dup"})
    r2 = client.post("/shorten", data={"long_url": "https://example.com/dup"})
    c1 = _extract_code(re.search(r'value="([^"]+)"', r1.text).group(1))
    c2 = _extract_code(re.search(r'value="([^"]+)"', r2.text).group(1))
    assert c1 == c2
