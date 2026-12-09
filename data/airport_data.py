EXPECTED_AIRPORT = {
    "id": "KIX",
    "type": "airport",
    "attributes": {
        "name": "Kansai International Airport",
        "city": "Osaka",
        "country": "Japan",
        "iata": "KIX",
        "icao": "RJBB",
        "latitude": "34.427299",
        "longitude": "135.244003",
        "altitude": 26,
        "timezone": "Asia/Tokyo"
    }
}


EXPECTED_CALCULATED_DISTANCE = {
    "valid_airports": {
        "id": "KIX-NRT",
        "type": "airport_distance",
        "attributes": {
            "from_airport": {
                "id": 3158,
                "name": "Kansai International Airport",
                "city": "Osaka",
                "country": "Japan",
                "iata": "KIX",
                "icao": "RJBB",
                "latitude": "34.427299",
                "longitude": "135.244003",
                "altitude": 26,
                "timezone": "Asia/Tokyo"
            },
            "to_airport": {
                "id": 1721,
                "name": "Narita International Airport",
                "city": "Tokyo",
                "country": "Japan",
                "iata": "NRT",
                "icao": "RJAA",
                "latitude": "35.764702",
                "longitude": "140.386002",
                "altitude": 141,
                "timezone": "Asia/Tokyo"
            },
            "kilometers": 490.8053652969214,
            "miles": 304.76001022047103,
            "nautical_miles": 264.82908133654655
        }
    },

    "reversed_airports": {
        "id": "NRT-KIX",
        "type": "airport_distance",
        "attributes": {
            "from_airport": {
                "id": 1721,
                "name": "Narita International Airport",
                "city": "Tokyo",
                "country": "Japan",
                "iata": "NRT",
                "icao": "RJAA",
                "latitude": "35.764702",
                "longitude": "140.386002",
                "altitude": 141,
                "timezone": "Asia/Tokyo"
            },
            "to_airport": {
                "id": 3158,
                "name": "Kansai International Airport",
                "city": "Osaka",
                "country": "Japan",
                "iata": "KIX",
                "icao": "RJBB",
                "latitude": "34.427299",
                "longitude": "135.244003",
                "altitude": 26,
                "timezone": "Asia/Tokyo"
            },
            "kilometers": 490.8053652969214,
            "miles": 304.76001022047103,
            "nautical_miles": 264.82908133654655
        }
    },

    "same_airports": {
        "id": "KIX-KIX",
        "type": "airport_distance",
        "attributes": {
            "from_airport": {
                "id": 3158,
                "name": "Kansai International Airport",
                "city": "Osaka",
                "country": "Japan",
                "iata": "KIX",
                "icao": "RJBB",
                "latitude": "34.427299",
                "longitude": "135.244003",
                "altitude": 26,
                "timezone": "Asia/Tokyo"
            },
            "to_airport": {
                "id": 3158,
                "name": "Kansai International Airport",
                "city": "Osaka",
                "country": "Japan",
                "iata": "KIX",
                "icao": "RJBB",
                "latitude": "34.427299",
                "longitude": "135.244003",
                "altitude": 26,
                "timezone": "Asia/Tokyo"
            },
            "kilometers": 0.0,
            "miles": 0.0,
            "nautical_miles": 0.0
        }
    }
}
