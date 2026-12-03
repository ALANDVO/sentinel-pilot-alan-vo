# Backend tests
from tests.test_api import client, db  # noqa: F401  (shared fixtures)


EXPECTED_RESOURCE = {
    "version": {"name": "1.20", "protocol": 20},
    "players": {"max": 20, "online": 0},
    "description": {"text": "Sentinel Pilot", "extra": None},
    "favicon": None,
}


class TestProtocol:
    async def test_status_returns_resource_info(self, client):
        response = await client.post("/api/protocol/status")
        assert response.status_code == 200
        assert response.json() == EXPECTED_RESOURCE

    async def test_ping_returns_resource_info(self, client):
        response = await client.post("/api/protocol/ping")
        assert response.status_code == 200
        assert response.json() == EXPECTED_RESOURCE
