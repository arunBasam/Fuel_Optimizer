import pandas as pd
import time
from geopy.geocoders import Nominatim

ROUTE_STATES = {
    "TX",
    "OK",
    "AR",
    "TN",
    "VA",
    "WV",
    "PA",
    "NJ",
    "NY"
}

geolocator = Nominatim(user_agent="fuel_route_optimizer")

df = pd.read_csv("data/fuel_prices.csv")

df = df[df["State"].isin(ROUTE_STATES)]

locations = (
    df[["City", "State"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

results = []

for idx, row in locations.iterrows():

    city = str(row["City"]).strip()
    state = str(row["State"]).strip()

    try:

        location = geolocator.geocode(
            f"{city}, {state}, USA"
        )

        if location:

            results.append({
                "City": city,
                "State": state,
                "Latitude": location.latitude,
                "Longitude": location.longitude
            })

            print(
                f"{idx+1}/{len(locations)} "
                f"{city}, {state}"
            )

    except Exception as e:
        print(e)

    time.sleep(1)

pd.DataFrame(results).to_csv(
    "data/city_coordinates.csv",
    index=False
)

print("Finished")