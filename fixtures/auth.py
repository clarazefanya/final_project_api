import pytest
import requests
from config.config import base_url
from data.auth_data import LOGIN_DATA

@pytest.fixture
def token():
    user = LOGIN_DATA["valid_user"]
    response = requests.post(f"{base_url}tokens",params=user)
    assert response.status_code == 200
    return response.json()["token"]