import pandas as pd
import time
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="fuel_route_optimizer")

df = pd.read_csv("data/fuel_prices.csv")

unique_locations = (
    df[["City", "State"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

results = []

for index, row in unique_locations.iterrows():

    city = str(row["City"]).strip()
    state = str(row["State"]).strip()

    try:
        location = geolocator.geocode(f"{city}, {state}, USA")

        if location:
            results.append({
                "City": city,
                "State": state,
                "Latitude": location.latitude,
                "Longitude": location.longitude
            })

            print(
                f"{index + 1}/{len(unique_locations)} -> {city}, {state}"
            )

        else:
            print(f"Not found: {city}, {state}")

    except Exception as e:
        print(e)

    time.sleep(1)

coords_df = pd.DataFrame(results)

coords_df.to_csv(
    "data/city_coordinates.csv",
    index=False
)

print("Done")