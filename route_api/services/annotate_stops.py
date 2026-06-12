from route_api.services.stop_projection import (
    nearest_route_index
)


def annotate_stops(
    nearby_stops,
    decoded_route,
    cumulative_distances
):

    annotated = []

    for stop in nearby_stops:

        idx = nearest_route_index(
            stop,
            decoded_route
        )

        

        stop["mile_marker"] = (
            cumulative_distances[idx]
        )

        annotated.append(stop)

    annotated.sort(
        key=lambda x: x["mile_marker"]
    )

    return annotated