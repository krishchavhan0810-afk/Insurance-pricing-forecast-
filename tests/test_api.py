import json
import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    return app.test_client()


def test_health(client):
    res = client.get('/health')
    assert res.status_code == 200
    data = res.get_json()
    assert 'status' in data and data['status'] == 'ok'


def test_predict_api_missing(client):
    res = client.post('/api/predict', json={})
    assert res.status_code == 400


def test_predict_api_success_or_model_unloaded(client):
    # This test accepts either a prediction (if model present) or 503 if model is not loaded. Tests should not fail for either case.
    payload = {"age": 29, "Gender": 1, "bmi": 27.9, "children": 0, "smoker": 0, "region": 2}
    res = client.post('/api/predict', json=payload)
    assert res.status_code in (200, 503)
    if res.status_code == 200:
        data = res.get_json()
        assert 'prediction' in data
