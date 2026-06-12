import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()

from route_api.services.geocoding import get_coordinates
from route_api.services.routing import get_route
from route_api.services.route_utils import decode_route
from route_api.services.truckstop_locator import create_route_line
from route_api.services.truckstop_service import load_truckstops
from route_api.services.route_matching import find_stops_near_route
from route_api.services.route_progress import cumulative_route_distances
from route_api.services.annotate_stops import annotate_stops

start = get_coordinates("Dallas, TX")
end = get_coordinates("New York, NY")

route = get_route(start, end)

decoded = decode_route(route["geometry"])

route_line = create_route_line(decoded)

truckstops = load_truckstops()

nearby = find_stops_near_route(
    route_line,
    truckstops
)

distances = cumulative_route_distances(
    decoded
)

annotated = annotate_stops(
    nearby,
    decoded,
    distances
)

print(f"Truck Stops: {len(truckstops)}")
print(f"Nearby Stops: {len(nearby)}")
print(f"Annotated Stops: {len(annotated)}")

for stop in annotated[:10]:
    print(
        stop["city"],
        stop["state"],
        stop["price"],
        round(stop["mile_marker"], 1)
    )

print("Route loaded")

truckstops = load_truckstops()
print("Truckstops loaded")

nearby = find_stops_near_route(
    route_line,
    truckstops
)
print("Nearby found")

distances = cumulative_route_distances(
    decoded
)
print("Distances calculated")

annotated = annotate_stops(
    nearby,
    decoded,
    distances
)
print("Annotated")

print("\nLAST 10 STOPS\n")

for stop in annotated[-10:]:
    print(
        stop["city"],
        stop["state"],
        stop["price"],
        round(stop["mile_marker"], 1)
    )

from route_api.services.fuel_optimizer import (
    optimize_fuel_stops
)

fuel_stops = optimize_fuel_stops(
    annotated,
    distances[-1]
)

print("\nOPTIMIZED FUEL STOPS\n")

for stop in fuel_stops:
    print(
        stop["city"],
        stop["state"],
        stop["price"],
        round(stop["mile_marker"], 1)
    )

from route_api.services.fuel_cost import (
    calculate_fuel_cost
)

cost = calculate_fuel_cost(
    fuel_stops,
    distances[-1]
)

print("\nTOTAL COST")
print(cost)