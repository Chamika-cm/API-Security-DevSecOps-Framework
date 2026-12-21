import os
import pytest
import requests


def _login(base_url: str, email: str, password: str) -> str:
    if not email or not password:
        pytest.skip("Set CRAPI_USER*_EMAIL and CRAPI_USER*_PASSWORD in environment.")
    resp = requests.post(
        f"{base_url}/identity/api/auth/login",
        json={"email": email, "password": password},
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()
    token = data.get("token") or data.get("accessToken")
    assert token, f"Login succeeded without JWT token: {data}"
    return token


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("CRAPI_BASE_URL", "http://localhost:8888").rstrip("/")


@pytest.fixture(scope="session")
def user1_headers(base_url: str) -> dict[str, str]:
    token = _login(
        base_url,
        os.getenv("CRAPI_USER1_EMAIL", ""),
        os.getenv("CRAPI_USER1_PASSWORD", ""),
    )
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture(scope="session")
def user2_headers(base_url: str) -> dict[str, str]:
    token = _login(
        base_url,
        os.getenv("CRAPI_USER2_EMAIL", ""),
        os.getenv("CRAPI_USER2_PASSWORD", ""),
    )
    return {"Authorization": f"Bearer {token}"}
