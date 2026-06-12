# Fuel Route Optimizer

## Overview

Fuel Route Optimizer is a Django REST API that calculates an optimal driving route between two locations in the United States and identifies cost-effective fuel stops along the route.

The application uses routing data, truck stop fuel prices, and vehicle constraints to estimate total fuel costs and recommended fueling locations.

---

## Features

* Route generation between two US locations
* Fuel stop optimization based on fuel prices
* Support for multiple fuel stops
* Total fuel cost calculation
* Vehicle range constraint of 500 miles
* Fuel efficiency assumption of 10 MPG
* Cached city coordinates for improved performance
* REST API built with Django REST Framework

---

## Tech Stack

* Django 5.2.15
* Django REST Framework
* OpenRouteService
* Geopy
* Shapely
* Pandas
* SQLite

---

## Project Structure

```text
fuel_route_optimizer/
│
├── config/
├── route_api/
│   ├── services/
│   ├── models.py
│   ├── views.py
│   └── serializers.py
│
├── data/
│   └── fuel_prices.csv
│
├── manage.py
├── requirements.txt
├── README.md
└── .env.example
```

## Assumptions

* Vehicle maximum range: 500 miles
* Vehicle fuel efficiency: 10 miles per gallon
* Fuel prices are sourced from the provided OPIS truck stop dataset
* Start and destination locations are within the United States

---

## Installation

```bash
git clone <repository-url>
cd fuel_route_optimizer

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver
```

---

## Environment Variables

Create a `.env` file:

```env
ORS_API_KEY=YOUR_OPENROUTESERVICE_API_KEY
```

---

## API Endpoint

### POST /api/route/

Request:

```json
{
    "start": "Dallas, TX",
    "end": "New York, NY"
}
```

Response:

```json
{
    "start": "Dallas, TX",
    "end": "New York, NY",
    "distance_miles": 1550.73,
    "fuel_cost": 451.47,
    "fuel_stops": [],
    "route_point_count": 11852,
    "route_preview": []
}
```

---

## Optimization Process

1. Convert start and destination into coordinates.
2. Retrieve route from OpenRouteService.
3. Decode route geometry.
4. Identify truck stops near the route.
5. Project truck stops onto the route.
6. Select cost-effective fuel stops while respecting the 500-mile range limit.
7. Calculate total fuel cost.
8. Return route and fueling information through the API.

---

## Performance Considerations

* City coordinates are cached in the database.
* Route API is called only once per request.
* Fuel data is loaded locally from the provided dataset.
* Cached coordinates reduce external geocoding requests.

---

## Author

Arun Kumar
