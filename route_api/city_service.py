from route_api.models import CityCoordinate
from geopy.geocoders import Nominatim

geolocator = Nominatim(
    user_agent="fuel_route_optimizer"
)


def get_or_create_coordinates(city, state):

    existing = CityCoordinate.objects.filter(
        city=city,
        state=state
    ).first()

    if existing:
        return {
            "latitude": existing.latitude,
            "longitude": existing.longitude
        }

    location = geolocator.geocode(
        f"{city}, {state}, USA"
    )

    if not location:
        return None

    CityCoordinate.objects.create(
        city=city,
        state=state,
        latitude=location.latitude,
        longitude=location.longitude
    )

    return {
        "latitude": location.latitude,
        "longitude": location.longitude
    }