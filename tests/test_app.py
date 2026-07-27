from fastapi.testclient import TestClient

from app import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"
    assert data["service"] == "cancer-api"
    assert data["model_loaded"] is True


def test_prediction_endpoint():
    payload = {
        "features": [
            14.2,
            20.1,
            92.0,
            600.0,
            0.1,
            0.12,
            0.1,
            0.06,
            0.18,
            0.06,
            0.5,
            1.2,
            3.5,
            40.0,
            0.006,
            0.03,
            0.04,
            0.015,
            0.02,
            0.004,
            16.0,
            25.0,
            105.0,
            750.0,
            0.14,
            0.3,
            0.35,
            0.12,
            0.25,
            0.08
        ]
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert "prediction" in data