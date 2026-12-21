import requests


def test_unauthenticated_profile_rejected(base_url: str):
    resp = requests.get(f"{base_url}/identity/api/v2/user/dashboard", timeout=10)
    assert resp.status_code in (401, 403, 404)


def test_malformed_bearer_token_rejected(base_url: str):
    resp = requests.get(
        f"{base_url}/identity/api/v2/user/dashboard",
        headers={"Authorization": "Bearer invalid.jwt.token"},
        timeout=10,
    )
    assert resp.status_code in (401, 403, 404)
