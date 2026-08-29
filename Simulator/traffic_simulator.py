import requests
import time
import random


API_URL = "http://127.0.0.1:8000/api/traffic/update"


roads = [
    {
        "road_id": "R1",
        "name": "Park Street",
        "lat": 22.553,
        "lng": 88.351
    },
    {
        "road_id": "R2",
        "name": "AJC Bose Road",
        "lat": 22.545,
        "lng": 88.365
    },
    {
        "road_id": "R3",
        "name": "EM Bypass",
        "lat": 22.510,
        "lng": 88.400
    }
]


print("🚦 ResQNet Traffic Simulator Started")
print("---------------------------------------")


while True:

    for road in roads:

        traffic_level = random.choice([
            "LOW",
            "MEDIUM",
            "HIGH",
            "CRITICAL"
        ])


        if traffic_level == "LOW":

            speed = random.randint(35, 50)

        elif traffic_level == "MEDIUM":

            speed = random.randint(20, 35)

        elif traffic_level == "HIGH":

            speed = random.randint(10, 20)

        else:

            speed = random.randint(3, 10)


        data = {
            "road_id": road["road_id"],
            "name": road["name"],
            "lat": road["lat"],
            "lng": road["lng"],
            "traffic_level": traffic_level,
            "speed": speed
        }


        try:

            response = requests.post(
                API_URL,
                json=data
            )

            print(
                f"🚦 {road['name']} → "
                f"{traffic_level} | "
                f"{speed} km/h"
            )

        except Exception as error:

            print(
                "❌ Traffic API error:",
                error
            )


    print("---------------------------------------")

    time.sleep(5)
    