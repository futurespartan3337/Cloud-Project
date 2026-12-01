from app.main import app


def test_index_returns_ok():
    client = app.test_client()
    response = client.get("/")
    data = response.get_json()
    assert response.status_code == 200
    assert data["status"] == "ok"


def test_healthz_endpoint():
    client = app.test_client()
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_info_endpoint():
    client = app.test_client()
    response = client.get("/info")
    data = response.get_json()
    assert response.status_code == 200
    assert data["runtime"] == "k3s-flask-gunicorn"


def test_demo_endpoint():
    client = app.test_client()
    response = client.get("/demo")
    data = response.get_json()
    assert response.status_code == 200
    assert data["demo"] == "live-push-verified"
