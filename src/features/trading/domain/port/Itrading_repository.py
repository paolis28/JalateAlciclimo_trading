from abc import ABC, abstractmethod
from src.features.trading.domain.entities.trading import Route

class RouteRepository(ABC):
    @abstractmethod
    def create(self, route: Route):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, id_ruta: int):
        pass

    @abstractmethod
    def delete(self, id_ruta: int):
        pass
