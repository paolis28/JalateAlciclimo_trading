from pydantic import BaseModel

class Route(BaseModel):
    id_evento: int | None = None
    id_usuario: int | None = None
    nombre: str
    descripcion: str | None = None
    origen: str | None = None  # texto: "Tuxtla Gutiérrez, Chiapas"
    destino: str | None = None # texto: "Cañón del Sumidero"
    distancia: float | None = None
    duracion: float | None = None
    polyline: str | None = None  # para dibujar la ruta en el mapa
    url_mapa: str | None = None  # (opcional) imagen del mapa
    lat_inicio: str | None = None
    lng_inicio: str | None = None
    lat_fin: str | None = None
    lng_fin: str | None = None
