
import json
import time

import pytest
import requests
from config.config import base_url
from data.airport_data import EXPECTED_CALCULATED_DISTANCE

endpoint = f"{base_url}airports/distance"

# Calculate distance with existing airport code in request body ("from" and "to")
def test_calculate_distance_existing_airport_codes():
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload)

    assert response.status_code == 200
    
    actual_data = response.json()["data"]
    expected_data = EXPECTED_CALCULATED_DISTANCE["valid_airports"]
    assert actual_data == expected_data

# Calculate distance with reversed airport codes
def test_calculate_distance_reversed_airport_codes():
    payload = {
        "from": "NRT",
        "to": "KIX"
    }
    response = requests.post(endpoint, data=payload)

    assert response.status_code == 200

    actual_data = response.json()["data"]
    expected_data = EXPECTED_CALCULATED_DISTANCE["reversed_airports"]
    assert actual_data == expected_data

    # Distance must remain identical when airport codes are reversed
    original_distance = EXPECTED_CALCULATED_DISTANCE["valid_airports"]["attributes"]
    reversed_distance = actual_data["attributes"]

    assert reversed_distance["kilometers"] == original_distance["kilometers"]
    assert reversed_distance["miles"] == original_distance["miles"]
    assert reversed_distance["nautical_miles"] == original_distance["nautical_miles"]

# Calculate distance with same airport code in request body
def test_calculate_distance_same_airport_code():
    payload = {
        "from": "KIX",
        "to": "KIX"
    }
    response = requests.post(endpoint, data=payload)

    assert response.status_code == 200

    actual_data = response.json()["data"]
    expected_data = EXPECTED_CALCULATED_DISTANCE["same_airports"]
    assert actual_data == expected_data

    # All distance values must be zero
    attributes = actual_data["attributes"]

    assert attributes["kilometers"] == 0
    assert attributes["miles"] == 0
    assert attributes["nautical_miles"] == 0

# Calculate distance with blank "from" and "to"
def test_calculate_distance_blank_from_and_to():
    payload = {
        "from": "",
        "to": ""
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with blank "from"
def test_calculate_distance_blank_from():
    payload = {
        "from": "",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with blank "to"
def test_calculate_distance_blank_to():
    payload = {
        "from": "KIX",
        "to": ""
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with not existing airport code in "from" and "to"
def test_calculate_distance_not_existing_airport_codes():
    payload = {
        "from": "ZZZ",
        "to": "VVV"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with not existing airport code in "from"
def test_calculate_distance_not_existing_from():
    payload = {
        "from": "ZZZ",
        "to": "KIX"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with not existing airport code in "to"
def test_calculate_distance_not_existing_to():
    payload = {
        "from": "KIX",
        "to": "ZZZ"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with lowercase airport code in "from" and "to"
def test_calculate_distance_lowercase_airport_codes():
    payload = {
        "from": "kix",
        "to": "nrt"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with lowercase airport code in "from"
def test_calculate_distance_lowercase_from():
    payload = {
        "from": "kix",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with lowercase airport code in "to"
def test_calculate_distance_lowercase_to():
    payload = {
        "from": "KIX",
        "to": "nrt"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with numeric airport code in "from" and "to"
def test_calculate_distance_numeric_airport_codes():
    payload = {
        "from": "111",
        "to": "222"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with numeric airport code in "from"
def test_calculate_distance_numeric_from():
    payload = {
        "from": "111",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422

# Calculate distance with numeric airport code in "to"
def test_calculate_distance_numeric_to():
    payload = {
        "from": "KIX",
        "to": "222"
    }
    response = requests.post(endpoint, data=payload)
    assert response.status_code == 422
    
# Use GET method
def test_calculate_distance_using_get_method():
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.get(endpoint, data=payload)
    assert response.status_code == 404

# Use DELETE method
def test_calculate_distance_using_delete_method():
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.delete(endpoint, data=payload)
    assert response.status_code == 404
    

## FAILURE SIMULATION ##
# Simulate server error (server-error)
def test_simulate_server_error():
    headers = {"X-simulate": "server-error"}
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload, headers=headers)
    assert response.status_code == 500

# Simulate service unavailable (service-unavailable)
def test_simulate_service_unavailable():
    headers = {"X-simulate": "service-unavailable"}
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload, headers=headers)

    assert response.status_code == 503
    assert response.headers["Retry-After"] == "30"

# Simulate malformed JSON (malformed-json)
def test_simulate_malformed_json():
    headers = {"X-simulate": "malformed-json"}
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload, headers=headers)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    with pytest.raises(json.JSONDecodeError):
        json.loads(response.text)

# Simulate wrong content type (wrong-content-type)
def test_simulate_wrong_content_type():
    headers = {"X-simulate": "wrong-content-type"}
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    response = requests.post(endpoint, data=payload, headers=headers)
    assert response.status_code == 200
    assert "text/html" in response.headers["Content-Type"]

# Simulate slow response (slow)
def test_simulate_slow_response():
    headers = {"X-simulate": "slow"}
    payload = {
        "from": "KIX",
        "to": "NRT"
    }
    
    #time.perf_counter() digunakan untuk mengukur durasi request
    start_time = time.perf_counter()
    response = requests.post(endpoint, data=payload, headers=headers)
    end_time = time.perf_counter()
    response_time = end_time - start_time

    assert response.status_code == 200
    assert response_time >= 2