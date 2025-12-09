from fastapi import APIRouter, Form, Depends
from src.features.auth.infrastructure.auth_utils import get_current_user
from src.features.trading.domain.entities.trading import Route
from src.features.trading.application.uses_cases.create_route_use_case import CreateRouteUseCase

router = APIRouter(prefix="/route", tags=["Rutas"])

@router.post("/create")
def create_route(
    nombre: str = Form(...),
    descripcion: str = Form(None),
    origen: str = Form(...),
    destino: str = Form(...),
    current_user: dict = Depends(get_current_user)
):
    route = Route(
        nombre=nombre,
        descripcion=descripcion,
        origen=origen,
        destino=destino,
        id_usuario=current_user["id_usuario"]
    )
    use_case = CreateRouteUseCase()
    result = use_case.execute(route)
    return {"message": "Ruta creada exitosamente", "data": result}


Rodrigo migangos