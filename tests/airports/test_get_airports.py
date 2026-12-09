import json
import time

import pytest
import requests
from config.config import base_url


endpoint = f"{base_url}airports"

# Retrieve all airports
def test_get_all_airports():
    response = requests.get(endpoint)
    assert response.status_code == 200
    assert response.json()["data"] is not None
    
# Retrieve airports from next page
def test_get_all_airports_next_page():
    params = {"page": 2}
    response = requests.get(endpoint, params=params)
    assert response.status_code == 200
    assert response.json()["data"] is not None
    
# Retrieve airports from the last page
def test_get_all_airports_last_page():
    params = {"page": 203}
    response = requests.get(endpoint, params=params)
    assert response.status_code == 200
    assert response.json()["data"] is not None
    
# Retrieve airports beyond the last page
def test_get_all_airports_beyond_last_page():
    params = {"page": 204}
    response = requests.get(endpoint, params=params)
    assert response.status_code == 200
    assert response.json()["data"] == []
    
# Retrieve airports using page number 0
def test_get_all_airports_page_zero():
    params = {"page": 0}
    response = requests.get(endpoint, params=params)
    assert response.status_code == 404

# Retrieve airports using negative page number
def test_get_all_airports_negative_page():
    params = {"page": -1}
    response = requests.get(endpoint, params=params)
    assert response.status_code == 404
    
# Use POST method
def test_get_all_airports_using_post_method():
    response = requests.post(endpoint)
    assert response.status_code == 404

# Use DELETE method
def test_get_all_airports_using_delete_method():
    response = requests.delete(endpoint)
    assert response.status_code == 404

## FAILURE SIMULATION ##
# Simulate server error (server-error)
def test_simulate_server_error():
    headers = {"X-simulate": "server-error"}
    response = requests.get(endpoint, headers=headers)
    assert response.status_code == 500

# Simulate service unavailable (service-unavailable)
def test_simulate_service_unavailable():
    headers = {"X-simulate": "service-unavailable"}
    response = requests.get(endpoint, headers=headers)

    assert response.status_code == 503
    assert response.headers["Retry-After"] == "30"

# Simulate malformed JSON (malformed-json)
def test_simulate_malformed_json():
    headers = {"X-simulate": "malformed-json"}
    response = requests.get(endpoint, headers=headers)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    # memastikan bahwa response body gagal dibaca sebagai JSON
    with pytest.raises(json.JSONDecodeError):
        json.loads(response.text)

# Simulate wrong content type (wrong-content-type)
def test_simulate_wrong_content_type():
    headers = {"X-simulate": "wrong-content-type"}
    response = requests.get(endpoint, headers=headers)
    assert response.status_code == 200
    assert "text/html" in response.headers["Content-Type"]

# Simulate slow response (slow)
def test_simulate_slow_response():
    headers = {"X-simulate": "slow"}

    #time.perf_counter() digunakan untuk mengukur durasi request
    start_time = time.perf_counter()
    response = requests.get(endpoint, headers=headers)
    end_time = time.perf_counter()
    response_time = end_time - start_time

    assert response.status_code == 200
    assert response_time >= 2