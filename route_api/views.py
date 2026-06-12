from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from .serializers import RouteRequestSerializer

from .services.geocoding import get_coordinates
from .services.routing import get_route
from .services.route_utils import decode_route
from .services.truckstop_locator import create_route_line
from .services.truckstop_service import load_truckstops
from .services.route_matching import find_stops_near_route
from .services.route_progress import cumulative_route_distances
from .services.annotate_stops import annotate_stops
from .services.fuel_optimizer import optimize_fuel_stops
from .services.fuel_cost import calculate_fuel_cost


class RouteAPIView(APIView):

    def post(self, request):

        serializer = RouteRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        start = serializer.validated_data["start"]
        end = serializer.validated_data["end"]

        start_coords = get_coordinates(start)
        end_coords = get_coordinates(end)

        route = get_route(
            start_coords,
            end_coords
        )

        decoded = decode_route(
            route["geometry"]
        )

        route_line = create_route_line(
            decoded
        )

        truckstops = load_truckstops()

        nearby = find_stops_near_route(
            route_line,
            truckstops
        )

        distances = cumulative_route_distances(
            decoded
        )

        annotated = annotate_stops(
            nearby,
            decoded,
            distances
        )

        fuel_stops = optimize_fuel_stops(
            annotated,
            distances[-1]
        )

        total_cost = calculate_fuel_cost(
            fuel_stops,
            distances[-1]
        )

        return Response({
            "start": start,
            "end": end,
            "distance_miles": round(
                distances[-1],
                2
            ),
            "fuel_cost": total_cost,
            "fuel_stops": fuel_stops,
            "route_point_count": len(decoded),
"route_preview": decoded[:100]
        })