from __future__ import annotations


class MetroStation:
    def __init__(
        self,
        station_code: str,
        station_name: str,
        district: str,
        nearby_landmark: str,
        travel_minutes_from_previous: int
    ):
        self.station_code = station_code.strip().upper()
        self.station_name = station_name.strip().title()
        self.district = district.strip().title()
        self.nearby_landmark = nearby_landmark.strip().title()
        self.travel_minutes_from_previous = int(travel_minutes_from_previous)

        self.previous_station: MetroStation | None = None
        self.next_station: MetroStation | None = None

    def summary(self) -> str:
        return (
            f"{self.station_code} | {self.station_name} | "
            f"Distrito: {self.district} | "
            f"Lugar cercano: {self.nearby_landmark} | "
            f"Minutos desde la anterior: {self.travel_minutes_from_previous}"
        )