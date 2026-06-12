from shapely.geometry import Point, LineString


def create_route_line(decoded_route):

    coordinates = [
        (point["longitude"], point["latitude"])
        for point in decoded_route
    ]

    return LineString(coordinates)