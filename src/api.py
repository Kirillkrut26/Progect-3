from abc import ABC, abstractmethod

from requests import get


class BaseApi(ABC):
    """Абстрактный базовый класс для работы с внешними API."""
    @abstractmethod
    def get_aeroplanes(self, country: str):
        pass


class AeroplanesAPI(BaseApi):
    """Класс для получения географических координат страны и данных о самолётах в её воздушном пространстве."""
    def __init__(self) -> None:
        self.__openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.__opensky_url = "https://opensky-network.org/api/states/all?"
        self.__aeroplanes = None

    @property
    def opensky_url(self):
        return self.__opensky_url

    @property
    def openstreetmap_url(self):
        return self.__openstreetmap_url

    @property
    def aeroplanes(self):
        return self.__aeroplanes

    def get_aeroplanes(self, country: str) -> list:
        """Получает координаты границ страны через Nominatim и возвращает список активных рейсов от OpenSky Network."""
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }

        params_nominatim = {
            "country": country,
            "format": "json",
            "limit": 1,
        }
        try:
            response = get(
                url=self.openstreetmap_url,
                params=params_nominatim,
                headers=headers_nominatim,
            )
            if response.status_code != 200:
                print("Ошибка ответа Nominatim")
                return []
            data = response.json()
        except ConnectionError:
            print("Connection error")
            return []

        try:
            geo_coordinates = data[0].get("boundingbox")
        except IndexError:
            return []
        else:
            params = {
                "lamin": geo_coordinates[0],
                "lamax": geo_coordinates[1],
                "lomin": geo_coordinates[2],
                "lomax": geo_coordinates[3],
            }

        response = get(url=self.opensky_url, params=params)

        self.__aeroplanes = response.json()

        return self.aeroplanes.get("states") or []