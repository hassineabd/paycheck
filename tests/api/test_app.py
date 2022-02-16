import pytest
from paycheck.api.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_calc_basic(client):
    r = client.post("/calc", json={"brut": 3000, "cadre": False, "year": 2022})
    assert r.status_code == 200
    d = r.get_json()
    assert d["brut"] == 3000
    assert d["net"] < 3000


def test_calc_validation_error(client):
    r = client.post("/calc", json={"brut": -1})
    assert r.status_code == 400
