import pandas as pd
from route_api.models import CityCoordinate


def load_truckstops():

    df = pd.read_csv("data/fuel_prices.csv")

    coord_map = {
        (c.city.strip(), c.state.strip()):
        (c.latitude, c.longitude)
        for c in CityCoordinate.objects.all()
    }

    truckstops = []

    for _, row in df.iterrows():

        key = (
            str(row["City"]).strip(),
            str(row["State"]).strip()
        )

        if key not in coord_map:
            continue

        latitude, longitude = coord_map[key]

        truckstops.append({
            "truckstop": row["Truckstop Name"],
            "city": row["City"],
            "state": row["State"],
            "price": float(row["Retail Price"]),
            "latitude": latitude,
            "longitude": longitude
        })

    return truckstops