
import pytest


@pytest.mark.parametrize("route", [
    "/",
    "/health",
    "/tasks",
])
def test_security_headers_present(client, route):
    response = client.get(route)

    assert response.headers.get("X-Content-Type-Options") == "nosniff"
    assert response.headers.get("Content-Security-Policy") == (
        "default-src 'none'; "
        "frame-ancestors 'none'; "
        "form-action 'self'; "
        "base-uri 'self'"
    )
    assert response.headers.get("Cache-Control") == "no-store"
