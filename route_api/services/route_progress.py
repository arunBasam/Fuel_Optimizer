from geopy.distance import geodesic


def cumulative_route_distances(decoded_route):

    distances = [0]

    total = 0

    for i in range(1, len(decoded_route)):

        prev = (
            decoded_route[i - 1]["latitude"],
            decoded_route[i - 1]["longitude"]
        )

        curr = (
            decoded_route[i]["latitude"],
            decoded_route[i]["longitude"]
        )

        total += geodesic(
            prev,
            curr
        ).miles

        distances.append(total)

    return distances
