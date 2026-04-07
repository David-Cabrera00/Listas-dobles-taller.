from __future__ import annotations
from metro_station import MetroStation


class TouristMetroLine:
    def __init__(self, line_name: str):
        self.line_name = line_name
        self.first_station: MetroStation | None = None
        self.last_station: MetroStation | None = None
        self.current_station: MetroStation | None = None

    def is_empty(self) -> bool:
        return self.first_station is None

    def _normalize_code(self, station_code: str) -> str:
        return station_code.strip().upper()

    def find_station(self, station_code: str) -> MetroStation | None:
        target_code = self._normalize_code(station_code)
        pointer = self.first_station

        while pointer:
            if pointer.station_code == target_code:
                return pointer
            pointer = pointer.next_station

        return None

    def _validate_unique_station(self, station: MetroStation) -> None:
        if self.find_station(station.station_code):
            raise ValueError("Ya existe una estación con ese código.")

    def add_station_to_start(self, station: MetroStation) -> None:
        self._validate_unique_station(station)

        if self.is_empty():
            self.first_station = station
            self.last_station = station
            self.current_station = station
            return

        station.next_station = self.first_station
        self.first_station.previous_station = station
        self.first_station = station

    def add_station_to_end(self, station: MetroStation) -> None:
        self._validate_unique_station(station)

        if self.is_empty():
            self.first_station = station
            self.last_station = station
            self.current_station = station
            return

        station.previous_station = self.last_station
        self.last_station.next_station = station
        self.last_station = station

    def insert_station_after(self, reference_code: str, new_station: MetroStation) -> None:
        self._validate_unique_station(new_station)

        reference_station = self.find_station(reference_code)
        if not reference_station:
            raise ValueError("La estación de referencia no existe.")

        if reference_station == self.last_station:
            new_station.previous_station = self.last_station
            self.last_station.next_station = new_station
            self.last_station = new_station
            return

        following_station = reference_station.next_station

        new_station.previous_station = reference_station
        new_station.next_station = following_station
        reference_station.next_station = new_station

        if following_station:
            following_station.previous_station = new_station

    def remove_station(self, station_code: str) -> MetroStation:
        station = self.find_station(station_code)
        if not station:
            raise ValueError("La estación no fue encontrada.")

        if station.previous_station:
            station.previous_station.next_station = station.next_station
        else:
            self.first_station = station.next_station

        if station.next_station:
            station.next_station.previous_station = station.previous_station
        else:
            self.last_station = station.previous_station

        if self.current_station == station:
            if station.next_station:
                self.current_station = station.next_station
            else:
                self.current_station = station.previous_station

        station.previous_station = None
        station.next_station = None

        if self.first_station is None:
            self.last_station = None
            self.current_station = None

        return station

    def move_to_next_station(self) -> MetroStation | None:
        if not self.current_station:
            return None

        if self.current_station.next_station:
            self.current_station = self.current_station.next_station
            return self.current_station

        return None

    def move_to_previous_station(self) -> MetroStation | None:
        if not self.current_station:
            return None

        if self.current_station.previous_station:
            self.current_station = self.current_station.previous_station
            return self.current_station

        return None

    def total_stations(self) -> int:
        counter = 0
        pointer = self.first_station

        while pointer:
            counter += 1
            pointer = pointer.next_station

        return counter

    def total_travel_minutes(self) -> int:
        total = 0
        pointer = self.first_station

        while pointer:
            total += pointer.travel_minutes_from_previous
            pointer = pointer.next_station

        return total

    def average_segment_minutes(self) -> float:
        total = self.total_stations()
        if total == 0:
            return 0.0
        return self.total_travel_minutes() / total

    def get_forward_route(self) -> list[str]:
        lines = []
        pointer = self.first_station
        position = 1

        while pointer:
            marker = "  <- ACTUAL" if pointer == self.current_station else ""
            lines.append(f"{position}. {pointer.summary()}{marker}")
            pointer = pointer.next_station
            position += 1

        return lines

    def get_backward_route(self) -> list[str]:
        lines = []
        pointer = self.last_station
        position = 1

        while pointer:
            marker = "  <- ACTUAL" if pointer == self.current_station else ""
            lines.append(f"{position}. {pointer.summary()}{marker}")
            pointer = pointer.previous_station
            position += 1

        return lines

    def get_current_station_details(self) -> str:
        if not self.current_station:
            return "No hay una estación actual seleccionada."

        previous_name = (
            self.current_station.previous_station.station_name
            if self.current_station.previous_station else "Ninguna"
        )
        next_name = (
            self.current_station.next_station.station_name
            if self.current_station.next_station else "Ninguna"
        )

        return (
            f"Línea: {self.line_name}\n"
            f"Código: {self.current_station.station_code}\n"
            f"Estación: {self.current_station.station_name}\n"
            f"Distrito: {self.current_station.district}\n"
            f"Lugar cercano: {self.current_station.nearby_landmark}\n"
            f"Minutos desde la anterior: {self.current_station.travel_minutes_from_previous}\n"
            f"Anterior: {previous_name}\n"
            f"Siguiente: {next_name}"
        )

    def clear_line(self) -> None:
        self.first_station = None
        self.last_station = None
        self.current_station = None