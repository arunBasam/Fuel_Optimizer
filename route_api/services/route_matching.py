from shapely.geometry import Point


def find_stops_near_route(
    route_line,
    truckstops,
    max_distance=0.5
):
    """
    max_distance is roughly ~35-40 miles.
    We'll tune later.
    """

    nearby = []

    for stop in truckstops:

        point = Point(
            stop["longitude"],
            stop["latitude"]
        )

        distance = route_line.distance(point)

        if distance <= max_distance:

            stop["distance_to_route"] = distance

            nearby.append(stop)

    return nearby