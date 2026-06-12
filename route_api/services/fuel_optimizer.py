MAX_RANGE = 500


def optimize_fuel_stops(
    annotated_stops,
    route_distance
):

    selected = []

    current_mile = 0

    while current_mile + MAX_RANGE < route_distance:

        reachable = [
            stop
            for stop in annotated_stops
            if current_mile + 300 <= stop["mile_marker"] <= current_mile + MAX_RANGE
        ]

        if not reachable:
            break

        cheapest = min(
            reachable,
            key=lambda x: x["price"]
        )

        selected.append(cheapest)

        current_mile = cheapest["mile_marker"]

    return selected