import requests


OSRM_URL = "https://router.project-osrm.org/route/v1/driving"


def calculate_route(
    start_lat,
    start_lng,
    end_lat,
    end_lng
):

    coordinates = (
        f"{start_lng},{start_lat};"
        f"{end_lng},{end_lat}"
    )

    url = f"{OSRM_URL}/{coordinates}"

    params = {
        "overview": "full",
        "geometries": "geojson",
        "steps": "true"
    }

    response = requests.get(
        url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if data.get("code") != "Ok":
        raise Exception(
            "Route calculation failed"
        )

    route = data["routes"][0]

    return {
        "success": True,

        "distance_km":
            round(
                route["distance"] / 1000,
                2
            ),

        "duration_minutes":
            round(
                route["duration"] / 60,
                2
            ),

        "geometry":
            route["geometry"]
    }