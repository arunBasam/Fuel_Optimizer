from geopy.geocoders import Nominatim


geolocator = Nominatim(user_agent="fuel_route_optimizer")


def get_coordinates(location_name):
    """
    Convert location name to latitude and longitude
    """

    location = geolocator.geocode(location_name)

    if not location:
        return None

    return {
        "latitude": location.latitude,
        "longitude": location.longitude
    }