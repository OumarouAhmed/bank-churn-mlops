import os
import sys
from unittest.mock import patch

import numpy as np
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.main import app

client = TestClient(app)

TEST_CUSTOMER = {
    "CreditScore": 650,
    "Age": 35,
    "Tenure": 5,
    "Balance": 50000.0,
    "NumOfProducts": 2,
    "HasCrCard": 1,
    "IsActiveMember": 1,
    "EstimatedSalary": 75000.0,
    "Geography_Germany": 0,
    "Geography_Spain": 1
}


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Bank Churn Prediction API"


def test_docs_endpoint():
    response = client.get("/docs")
    assert response.status_code == 200


def test_predict_with_mock():
    with patch("app.main.model") as mock_model:
        mock_model.predict_proba.return_value = np.array([[0.2, 0.8]])
        response = client.post("/predict", json=TEST_CUSTOMER)
        assert response.status_code == 200
