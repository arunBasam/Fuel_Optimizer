import polyline


def decode_route(encoded_geometry):
    coordinates = polyline.decode(encoded_geometry)

    return [
        {
            "latitude": lat,
            "longitude": lon
        }
        for lat, lon in coordinates
    ]