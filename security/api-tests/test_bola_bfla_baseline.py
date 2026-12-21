import pytest
import requests


def test_vehicle_list_authenticated(base_url: str, user1_headers: dict[str, str]):
    resp = requests.get(
        f"{base_url}/identity/api/v2/vehicle/vehicles",
        headers=user1_headers,
        timeout=10,
    )
    assert resp.status_code == 200


@pytest.mark.xfail(reason="Baseline crAPI may expose cross-user records until hardened")
def test_bola_vehicle_access_blocked(base_url: str, user1_headers: dict[str, str], user2_headers: dict[str, str]):
    u2_vehicles = requests.get(
        f"{base_url}/identity/api/v2/vehicle/vehicles",
        headers=user2_headers,
        timeout=10,
    )
    u2_vehicles.raise_for_status()
    payload = u2_vehicles.json()
    vehicles = payload.get("vehicles") or payload.get("data") or []
    if not vehicles:
        pytest.skip("User 2 has no vehicles to test BOLA against.")

    target_id = vehicles[0].get("id") or vehicles[0].get("vehicle_id")
    assert target_id

    resp = requests.get(
        f"{base_url}/identity/api/v2/vehicle/{target_id}",
        headers=user1_headers,
        timeout=10,
    )
    assert resp.status_code in (401, 403, 404)
