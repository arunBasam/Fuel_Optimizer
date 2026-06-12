def nearest_route_index(
    stop,
    decoded_route
):

    best_idx = None
    best_distance = float("inf")

    stop_lat = stop["latitude"]
    stop_lon = stop["longitude"]

    # Skip points for testing
    for idx in range(0, len(decoded_route), 50):

        route_point = decoded_route[idx]

        distance = (
            (stop_lat - route_point["latitude"]) ** 2
            +
            (stop_lon - route_point["longitude"]) ** 2
        )

        if distance < best_distance:
            best_distance = distance
            best_idx = idx

    return best_idx