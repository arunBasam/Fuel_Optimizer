from django.core.management.base import BaseCommand
from geopy.geocoders import Nominatim
from route_api.models import CityCoordinate
from route_api.services.fuel_data import load_fuel_data
import time


class Command(BaseCommand):
    help = "Load city coordinates into database"

    def handle(self, *args, **kwargs):

        geolocator = Nominatim(
            user_agent="fuel_route_optimizer"
        )

        df = load_fuel_data()

        unique_locations = (
    df[["City", "State"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

        total = len(unique_locations)

        self.stdout.write(
            f"Processing {total} locations..."
        )

        for idx, row in unique_locations.iterrows():

            city = str(row["City"]).strip()
            state = str(row["State"]).strip()

            exists = CityCoordinate.objects.filter(
                city=city,
                state=state
            ).exists()

            if exists:
                continue

            try:

                location = geolocator.geocode(
                    f"{city}, {state}, USA"
                )

                if location:

                    CityCoordinate.objects.create(
                        city=city,
                        state=state,
                        latitude=location.latitude,
                        longitude=location.longitude
                    )

                    self.stdout.write(
                        f"{idx+1}/{total} -> {city}, {state}"
                    )

            except Exception as e:

                self.stdout.write(
                    self.style.ERROR(
                        f"{city}, {state}: {e}"
                    )
                )

            time.sleep(1)

        self.stdout.write(
            self.style.SUCCESS(
                "Finished loading coordinates."
            )
        )