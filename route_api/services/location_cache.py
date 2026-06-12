from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="fuel_route_optimizer")


def get_city_coordinates(city, state):
    location = geolocator.geocode(f"{city}, {state}, USA")

    if not location:
        return None

    return {
        "latitude": location.latitude,
        "longitude": location.longitude
    }