from app import app


def test_index_returns_200():
    r = app.test_client().get("/")
    assert r.status_code == 200


def test_health_ok():
    r = app.test_client().get("/health")
    assert r.get_json() == {"status": "ok"}