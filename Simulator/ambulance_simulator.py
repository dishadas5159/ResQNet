import requests
import time

API_URL = "http://127.0.0.1:8000/api/ambulance/location"

ambulance_id = "AMB001"

locations = [
    (22.5726, 88.3639),
    (22.5732, 88.3650),
    (22.5740, 88.3662),
    (22.5750, 88.3680),
    (22.5762, 88.3695),
    (22.5775, 88.3710),
    (22.5790, 88.3725),
    (22.5805, 88.3740)
]

print("🚑 ResQNet Ambulance Simulator Started")
print("---------------------------------------")

for lat, lng in locations:

    data = {
        "ambulance_id": ambulance_id,
        "lat": lat,
        "lng": lng,
        "speed": 45,
        "emergency": True
    }

    try:

        response = requests.post(
            API_URL,
            json=data
        )

        print(
            f"🚑 Ambulance → "
            f"Lat: {lat}, "
            f"Lng: {lng}"
        )

        print(
            "Server:",
            response.json()
        )

    except Exception as e:

        print("❌ Error:", e)

    time.sleep(2)

print("---------------------------------------")
print("🏁 Simulation completed")