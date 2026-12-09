import json
import time

import pytest
import requests

from config.config import base_url
from data.airport_data import EXPECTED_AIRPORT

endpoint = f"{base_url}airports"

# Retrieve airports with existing id
def test_get_airport_with_existing_id():
    airport_id = "KIX"
    response = requests.get(f"{endpoint}/{airport_id}")
    
    assert response.status_code == 200
    assert response.json()["data"] == EXPECTED_AIRPORT
    
# Retrieve airports with id that not exist
def test_get_airport_with_not_exist_id():
    airport_id = "ZZZ"
    response = requests.get(f"{endpoint}/{airport_id}")
    assert response.status_code == 404

# Retrieve airports with lowercase existing id
def test_get_airport_with_lowercase_id():
    airport_id = "kix"
    response = requests.get(f"{endpoint}/{airport_id}")
    assert response.status_code == 404

# Retrieve airports with numeric id
def test_get_airport_with_numeric_id():
    airport_id = "123"
    response = requests.get(f"{endpoint}/{airport_id}")
    assert response.status_code == 404

# Use POST method
def test_get_airport_using_post_method():
    airport_id = "KIX"
    response = requests.post(f"{endpoint}/{airport_id}")
    assert response.status_code == 404
    
# Use DELETE method
def test_get_airport_using_delete_method():
    airport_id = "KIX"
    response = requests.delete(f"{endpoint}/{airport_id}")
    assert response.status_code == 404

## FAILURE SIMULATION ##
# Simulate server error (server-error)
def test_simulate_server_error():
    headers = {"X-simulate": "server-error"}
    airport_id = "KIX"
    response = requests.get(f"{endpoint}/{airport_id}", headers=headers)
    assert response.status_code == 500

# Simulate service unavailable (service-unavailable)
def test_simulate_service_unavailable():
    headers = {"X-simulate": "service-unavailable"}
    airport_id = "KIX"
    response = requests.get(f"{endpoint}/{airport_id}", headers=headers)

    assert response.status_code == 503
    assert response.headers["Retry-After"] == "30"

# Simulate malformed JSON (malformed-json)
def test_simulate_malformed_json():
    headers = {"X-simulate": "malformed-json"}
    airport_id = "KIX"
    response = requests.get(f"{endpoint}/{airport_id}", headers=headers)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    with pytest.raises(json.JSONDecodeError):
        json.loads(response.text)

# Simulate wrong content type (wrong-content-type)
def test_simulate_wrong_content_type():
    headers = {"X-simulate": "wrong-content-type"}
    airport_id = "KIX"
    response = requests.get(f"{endpoint}/{airport_id}", headers=headers)
    assert response.status_code == 200
    assert "text/html" in response.headers["Content-Type"]

# Simulate slow response (slow)
def test_simulate_slow_response():
    headers = {"X-simulate": "slow"}
    airport_id = "KIX"

    #time.perf_counter() digunakan untuk mengukur durasi request
    start_time = time.perf_counter()
    response = requests.get(f"{endpoint}/{airport_id}", headers=headers)
    end_time = time.perf_counter()
    response_time = end_time - start_time

    assert response.status_code == 200
    assert response_time >= 2