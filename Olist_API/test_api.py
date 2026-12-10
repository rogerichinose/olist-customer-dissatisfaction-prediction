import json
import copy
import joblib
import pandas as pd
import pytest
from fastapi.testclient import TestClient
from app import app, ROOT

@pytest.fixture(scope='module')
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture
def example():
    return json.loads((ROOT / 'example_request.json').read_text())

def test_health(client):
    assert client.get('/health').json() == {'status':'ok','features':27}

def test_prediction(client, example):
    r = client.post('/predict', json=example)
    assert r.status_code == 200, r.text
    a = app.state.artifact
    expected = a['model'].predict_proba(pd.DataFrame([example['features']], columns=list(a['schema'])))[0,1]
    assert r.json()['risk_score'] == pytest.approx(expected, abs=1e-12)
    assert r.json()['alert'] == int(expected >= .45)

@pytest.mark.parametrize('case', ['missing','extra','type','bool','category','hour'])
def test_invalid(client, example, case):
    f = example['features']
    if case == 'missing': f.pop('item_count')
    elif case == 'extra': f['bad_review'] = 1
    elif case == 'type': f['item_count'] = '4'
    elif case == 'bool': f['item_count'] = True
    elif case == 'category': f['customer_state'] = 12
    elif case == 'hour': f['purchase_hour'] = 99
    assert client.post('/predict',json=example).status_code == 422

def test_null(client, example):
    example['features']['avg_distance_km'] = None
    assert client.post('/predict',json=example).status_code == 200

def test_docs(client):
    assert client.get('/openapi.json').status_code == 200
