import json
import time

import pytest
import requests

from data.auth_data import LOGIN_DATA
from config.config import base_url

endpoint = f"{base_url}tokens"

# Request API token with valid email and password
def test_post_token_with_valid_data():
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.post(endpoint, params=params)
    assert response.status_code == 200
    json_response = response.json()
    assert json_response["token"] is not None
   
# Request API token with invalid/unregistered email
def test_post_token_with_invalid_email():
    params = {
        "email": LOGIN_DATA["unregistered_email"]["email"],
        "password": LOGIN_DATA["unregistered_email"]["password"]
    }
    response = requests.post(endpoint, params=params)
    assert response.status_code == 401

# Request API token with invalid/incorrect password    
def test_post_token_with_invalid_password():
    params = {
        "email": LOGIN_DATA["valid_email_invalid_password"]["email"],
        "password": LOGIN_DATA["valid_email_invalid_password"]["password"]
    }
    response = requests.post(endpoint, params=params)
    assert response.status_code == 401
    
# Request API token with blank email and password
def test_post_token_with_blank_email_password():
    params = {
        "email": "",
        "password": ""
    }
    response = requests.post(endpoint, params=params)
    assert response.status_code == 401

# Request API token with blank email
def test_post_token_with_blank_email():
    params = {
        "email": "",
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.post(endpoint, params=params)
    assert response.status_code == 401

# Request API token with blank password
def test_post_token_with_blank_password():
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": ""
    }
    response = requests.post(endpoint, params=params)
    assert response.status_code == 401
    
# Use GET method
def test_post_token_using_get_method():
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.get(endpoint, params=params)
    assert response.status_code == 404

# Use DELETE method
def test_post_token_using_delete_method():
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.delete(endpoint, params=params)
    assert response.status_code == 404
    
    
## FAILURE SIMULATION ##
# Simulate server error (server-error)
def test_simulate_server_error():
    headers = {"X-simulate": "server-error"}
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.post(endpoint, params=params, headers=headers)
    assert response.status_code == 500

# Simulate service unavailable (service-unavailable)
def test_simulate_service_unavailable():
    headers = {"X-simulate": "service-unavailable"}
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.post(endpoint, params=params, headers=headers)

    assert response.status_code == 503
    assert response.headers["Retry-After"] == "30"

# Simulate malformed JSON (malformed-json)
def test_simulate_malformed_json():
    headers = {"X-simulate": "malformed-json"}
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.post(endpoint, params=params, headers=headers)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    with pytest.raises(json.JSONDecodeError):
        json.loads(response.text)

# Simulate wrong content type (wrong-content-type)
def test_simulate_wrong_content_type():
    headers = {"X-simulate": "wrong-content-type"}
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    response = requests.post(endpoint, params=params, headers=headers)
    assert response.status_code == 200
    assert "text/html" in response.headers["Content-Type"]

# Simulate slow response (slow)
def test_simulate_slow_response():
    headers = {"X-simulate": "slow"}
    params = {
        "email": LOGIN_DATA["valid_user"]["email"],
        "password": LOGIN_DATA["valid_user"]["password"]
    }
    
    #time.perf_counter() digunakan untuk mengukur durasi request
    start_time = time.perf_counter()
    response = requests.post(endpoint, params=params, headers=headers)
    end_time = time.perf_counter()
    response_time = end_time - start_time

    assert response.status_code == 200
    assert response_time >= 2