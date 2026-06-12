import os
import requests
from dotenv import load_dotenv
load_dotenv()


def get_route(start_coords, end_coords):

    api_key = os.getenv("ORS_API_KEY")
   

    url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": api_key,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            [start_coords["longitude"], start_coords["latitude"]],
            [end_coords["longitude"], end_coords["latitude"]]
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=body
    )

    data = response.json()
    

    route = data["routes"][0]

    return {
        "distance_meters": route["summary"]["distance"],
        "duration_seconds": route["summary"]["duration"],
        "geometry": route["geometry"]
    }