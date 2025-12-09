from src.features.db.db_config import get_connection
from src.features.trading.domain.port.Itrading_repository import RouteRepository

class RouteRepositoryImpl(RouteRepository):
    def create(self, route):
        connection = get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO ruta (
            id_evento, id_usuario, nombre, descripcion, origen, destino,
            distancia, duracion, polyline, url_mapa, lat_inicio, lng_inicio,
            lat_fin, lng_fin
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            route.id_evento,
            route.id_usuario,
            route.nombre,
            route.descripcion,
            route.origen,
            route.destino,
            route.distancia,
            route.duracion,
            route.polyline,
            route.url_mapa,
            None,  # lat_inicio (puedes obtenerlas luego del API si quieres)
            None,  # lng_inicio
            None,  # lat_fin
            None   # lng_fin
        )

        cursor.execute(sql, values)
        connection.commit()
        route_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return {**route.dict(), "id_ruta": route_id}

    def get_all(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM ruta")
        result = cursor.fetchall()
        cursor.close()
        connection.close()
        return result

    def get_by_id(self, id_ruta: int):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM ruta WHERE id_ruta = %s", (id_ruta,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        return result

    def delete(self, id_ruta: int):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("DELETE FROM ruta WHERE id_ruta = %s", (id_ruta,))
        connection.commit()
        cursor.close()
        connection.close()
        return {"message": "Ruta eliminada correctamente"}
