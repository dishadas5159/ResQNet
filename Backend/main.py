from fastapi import FastAPI
from typing import Dict, Any
from fastapi.middleware.cors import CORSMiddleware
from services.routing import calculate_route
from pydantic import BaseModel
import requests


# =====================================================
# APP
# =====================================================

app = FastAPI(
    title="ResQNet",
    description="AI-Powered Emergency Response Network",
    version="1.0.0"
)


# =====================================================
# CORS
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================================
# TEMPORARY AMBULANCE DATA
# =====================================================

ambulance_data = {
    "ambulance_id": "AMB001",
    "lat": 22.5726,
    "lng": 88.3639,
    "speed": 40,
    "emergency": False
}


# =====================================================
# HOSPITAL DATABASE
# =====================================================

hospitals = [
    {
        "id": 1,
        "name": "Emergency Hospital A",
        "lat": 22.5394,
        "lng": 88.3422,
        "icu": 5,
        "trauma": True
    },
    {
        "id": 2,
        "name": "Emergency Hospital B",
        "lat": 22.5120,
        "lng": 88.3630,
        "icu": 2,
        "trauma": True
    },
    {
        "id": 3,
        "name": "Emergency Hospital C",
        "lat": 22.5958,
        "lng": 88.2636,
        "icu": 8,
        "trauma": False
    }
]


# =====================================================
# DATA MODELS
# =====================================================

class AmbulanceLocation(BaseModel):

    ambulance_id: str
    lat: float
    lng: float
    speed: float = 0.0
    emergency: bool = False


class RouteRequest(BaseModel):

    start_lat: float
    start_lng: float

    end_lat: float
    end_lng: float


# =====================================================
# HOME
# =====================================================

@app.get("/")
def home():

    return {
        "message": "ResQNet Emergency System is running",
        "status": "online"
    }


# =====================================================
# STATUS
# =====================================================

@app.get("/api/status")
def status():

    return {
        "system": "ResQNet",
        "status": "online"
    }


# =====================================================
# UPDATE AMBULANCE LOCATION
# =====================================================

@app.post("/api/ambulance/location")
def update_ambulance_location(
    data: AmbulanceLocation
):

    ambulance_data["ambulance_id"] = data.ambulance_id
    ambulance_data["lat"] = data.lat
    ambulance_data["lng"] = data.lng
    ambulance_data["speed"] = data.speed
    ambulance_data["emergency"] = data.emergency

    return {
        "success": True,
        "message": "Ambulance location updated",
        "ambulance": ambulance_data
    }
# =====================================================
# GET AMBULANCE LOCATION
# =====================================================

@app.get("/api/ambulance/location")
def get_ambulance_location():

    return {
        "success": True,
        "ambulance": ambulance_data
    }


# =====================================================
# GET HOSPITALS
# =====================================================

@app.get("/api/hospitals")
def get_hospitals():

    return {
        "success": True,
        "hospitals": hospitals
    }


# =====================================================
# ROUTE OPTIMIZATION
# =====================================================

@app.post("/api/route")
def get_route(data: dict):

    try:

        start_lat = data.get("start_lat")
        start_lng = data.get("start_lng")

        end_lat = data.get("end_lat")
        end_lng = data.get("end_lng")

        if None in [
            start_lat,
            start_lng,
            end_lat,
            end_lng
        ]:

            return {
                "success": False,
                "message": "Missing coordinates"
            }

        route = calculate_route(
            start_lat,
            start_lng,
            end_lat,
            end_lng
        )

        return route

    except Exception as e:

        print(
            "❌ Route error:",
            e
        )

        return {
            "success": False,
            "message": str(e)
        }
    # ==========================================


    
# TRAFFIC DATA
# ==========================================

traffic_data: Dict[str, Any] = {}


@app.post("/api/traffic/update")
def update_traffic(data: dict):

    road_id = data.get("road_id")

    traffic_data[road_id] = data

    print(
        f"🚦 Traffic updated: "
        f"{data.get('name')} → "
        f"{data.get('traffic_level')}"
    )

    return {
        "success": True,
        "message": "Traffic updated",
        "traffic": data
    }


@app.get("/api/traffic")
def get_traffic():

    return {
        "success": True,
        "traffic": traffic_data
    }


# =====================================================
# EMERGENCY GREEN CORRIDOR
# =====================================================

emergency_state = {
    "active": False,
    "ambulance_id": None,
    "hospital_id": None,
    "route_active": False
}


@app.post("/api/emergency/activate")
def activate_emergency(data: dict):

    emergency_state["active"] = True

    emergency_state["ambulance_id"] = data.get(
        "ambulance_id"
    )

    emergency_state["hospital_id"] = data.get(
        "hospital_id"
    )

    emergency_state["route_active"] = True

    print(
        f"🚨 EMERGENCY ACTIVATED | "
        f"Ambulance: {emergency_state['ambulance_id']} | "
        f"Hospital: {emergency_state['hospital_id']}"
    )

    return {
        "success": True,
        "message": "Emergency mode activated",
        "green_corridor": True,
        "emergency": emergency_state
    }


@app.post("/api/emergency/deactivate")
def deactivate_emergency():

    emergency_state["active"] = False
    emergency_state["route_active"] = False

    print("🟢 Emergency mode deactivated")

    return {
        "success": True,
        "message": "Emergency mode deactivated",
        "green_corridor": False,
        "emergency": emergency_state
    }


@app.get("/api/emergency/status")
def get_emergency_status():

    return {
        "success": True,
        "emergency": emergency_state
    }
# =====================================================
# AI EMERGENCY HOSPITAL RECOMMENDATION
# =====================================================

# =====================================================
# AI EMERGENCY HOSPITAL RECOMMENDATION
# =====================================================

@app.get("/api/recommend-hospital")
def recommend_hospital():

    hospitals = [
        {
            "id": 1,
            "name": "Emergency Hospital A",
            "lat": 22.5720,
            "lng": 88.3600,
            "icu": 12,
            "trauma": True
        },
        {
            "id": 2,
            "name": "Emergency Hospital B",
            "lat": 22.5800,
            "lng": 88.3750,
            "icu": 8,
            "trauma": True
        },
        {
            "id": 3,
            "name": "Emergency Hospital C",
            "lat": 22.5650,
            "lng": 88.3500,
            "icu": 20,
            "trauma": False
        }
    ]

    ambulance = ambulance_data

    best_hospital = None
    best_score = -1
    best_details = {}

    # ==========================================
    # CHECK EACH HOSPITAL
    # ==========================================

    for hospital in hospitals:

        score = 0

        # ==========================================
        # 1. ICU SCORE
        # ==========================================

        if hospital["icu"] >= 15:
            icu_score = 30

        elif hospital["icu"] >= 10:
            icu_score = 25

        elif hospital["icu"] >= 5:
            icu_score = 20

        else:
            icu_score = 10

        score += icu_score


        # ==========================================
        # 2. TRAUMA SCORE
        # ==========================================

        if hospital["trauma"]:
            trauma_score = 30
        else:
            trauma_score = 10

        score += trauma_score


        # ==========================================
        # 3. DISTANCE SCORE
        # ==========================================

        distance = (
            (
                (hospital["lat"] - ambulance["lat"]) ** 2
                +
                (hospital["lng"] - ambulance["lng"]) ** 2
            ) ** 0.5
        )


        if distance < 0.01:
            distance_score = 30

        elif distance < 0.02:
            distance_score = 25

        elif distance < 0.04:
            distance_score = 20

        else:
            distance_score = 10

        score += distance_score


        # ==========================================
        # 4. TRAFFIC SCORE
        # ==========================================

        traffic_score = 0
        traffic_status = "LOW"

        for road in traffic_data.values():

            level = road.get(
                "traffic_level",
                "LOW"
            )

            if level == "CRITICAL":

                traffic_score = -30
                traffic_status = "CRITICAL"
                break

            elif level == "HIGH":

                traffic_score = -20
                traffic_status = "HIGH"

            elif level == "MEDIUM":

                traffic_score = -10
                traffic_status = "MEDIUM"

            else:

                if traffic_score == 0:
                    traffic_score = 0
                    traffic_status = "LOW"

        score += traffic_score


        # ==========================================
        # SAVE BEST HOSPITAL
        # ==========================================

        if score > best_score:

            best_score = score

            best_hospital = hospital

            best_details = {
                "icu_score": icu_score,
                "trauma_score": trauma_score,
                "distance_score": distance_score,
                "traffic_score": traffic_score,
                "traffic_status": traffic_status
            }


    # ==========================================
    # FINAL RESPONSE
    # ==========================================

    return {

        "success": True,

        "recommended_hospital":
            best_hospital,

        "score":
            best_score,

        "decision_factors":
            best_details,

        "message":
            "Hospital selected using distance, ICU availability, trauma capability and traffic conditions."
    }

# =====================================================
# VIRTUAL TRAFFIC SIGNALS
# =====================================================

traffic_signals = [
    {
        "id": "SIG001",
        "name": "Park Street Signal",
        "lat": 22.5565,
        "lng": 88.3512,
        "status": "RED"
    },
    {
        "id": "SIG002",
        "name": "AJC Bose Road Signal",
        "lat": 22.5505,
        "lng": 88.3645,
        "status": "RED"
    },
    {
        "id": "SIG003",
        "name": "EM Bypass Signal",
        "lat": 22.5200,
        "lng": 88.3900,
        "status": "RED"
    }
]


@app.get("/api/traffic/signals")
def get_traffic_signals():

    return {
        "success": True,
        "signals": traffic_signals
    }


@app.post("/api/traffic/signals/activate")
def activate_signal_priority():

    for signal in traffic_signals:
        signal["status"] = "GREEN"

    print(
        "🟢 GREEN CORRIDOR ACTIVATED"
    )

    return {
        "success": True,
        "message": "Green corridor activated",
        "signals": traffic_signals
    }


@app.post("/api/traffic/signals/deactivate")
def deactivate_signal_priority():

    for signal in traffic_signals:
        signal["status"] = "RED"

    print(
        "🔴 Green corridor deactivated"
    )

    return {
        "success": True,
        "message": "Traffic signals restored",
        "signals": traffic_signals
    }