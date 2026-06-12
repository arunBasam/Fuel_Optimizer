MPG = 10
DEFAULT_FUEL_PRICE = 3.50


def calculate_fuel_cost(
    fuel_stops,
    route_distance
):

    total_cost = 0
    previous_mile = 0

    for stop in fuel_stops:

        segment_distance = (
            stop["mile_marker"] - previous_mile
        )

        gallons = segment_distance / MPG

        total_cost += (
            gallons * stop["price"]
        )

        previous_mile = stop["mile_marker"]

    remaining_distance = (
        route_distance - previous_mile
    )

    gallons = remaining_distance / MPG

    if fuel_stops:

        total_cost += (
            gallons *
            fuel_stops[-1]["price"]
        )

    else:

        total_cost += (
            gallons *
            DEFAULT_FUEL_PRICE
        )

    return round(total_cost, 2)