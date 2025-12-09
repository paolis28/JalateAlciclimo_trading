import os
import requests
from src.features.trading.infrastructure.trading_repository import RouteRepositoryImpl
from dotenv import load_dotenv

load_dotenv()

class CreateRouteUseCase:
    def __init__(self):
        self.repo = RouteRepositoryImpl()
        self.api_key = os.getenv("GOOGLE_MAPS_API_KEY")

    def execute(self, route):
        data_gmaps = self._get_directions(route.origen, route.destino)

        # Asignar los datos obtenidos desde la API
        route.distancia = data_gmaps["distancia_km"]
        route.duracion = data_gmaps["duracion_min"]
        route.polyline = data_gmaps["polyline"]
        route.url_mapa = data_gmaps["url_mapa"]
        route.lat_inicio = data_gmaps["lat_inicio"]
        route.lng_inicio = data_gmaps["lng_inicio"]
        route.lat_fin = data_gmaps["lat_fin"]
        route.lng_fin = data_gmaps["lng_fin"]

        # Guardar en la BD
        return self.repo.create(route)

    def _get_directions(self, origen, destino):
        url = (
            "https://maps.googleapis.com/maps/api/directions/json"
            f"?origin={origen}&destination={destino}&mode=bicycling&key={self.api_key}"
        )

        response = requests.get(url)
        data = response.json()

        if data["status"] != "OK":
            raise Exception(f"Error en Google Maps API: {data.get('error_message', 'Sin detalles')}")

        # Extraer la primera ruta y tramo
        route = data["routes"][0]
        leg = route["legs"][0]

        distancia_km = leg["distance"]["value"] / 1000
        duracion_min = leg["duration"]["value"] / 60
        polyline = route["overview_polyline"]["points"]

        # Coordenadas del inicio y fin
        start_location = leg["start_location"]  # {lat, lng}
        end_location = leg["end_location"]

        # Imagen del mapa con la ruta dibujada
        static_url = (
            f"https://maps.googleapis.com/maps/api/staticmap?"
            f"path=enc:{polyline}&size=600x400&key={self.api_key}"
        )

        return {
            "distancia_km": distancia_km,
            "duracion_min": duracion_min,
            "polyline": polyline,
            "url_mapa": static_url,
            "lat_inicio": start_location["lat"],
            "lng_inicio": start_location["lng"],
            "lat_fin": end_location["lat"],
            "lng_fin": end_location["lng"],
        }
