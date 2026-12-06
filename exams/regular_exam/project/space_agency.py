from project.astronauts.base_astronaut import BaseAstronaut
from project.astronauts.engineer_astronaut import EngineerAstronaut
from project.astronauts.scientist_astronaut import ScientistAstronaut
from project.stations.base_station import BaseStation
from project.stations.maintenance_station import MaintenanceStation
from project.stations.research_station import ResearchStation


class SpaceAgency:
    def __init__(self):
        self.astronauts: list[BaseAstronaut] = []
        self.stations: list[BaseStation] = []

    def add_astronaut(self, astronaut_type, astronaut_id_number, astronaut_salary):
        if astronaut_type not in ["EngineerAstronaut", "ScientistAstronaut"]:
            raise ValueError("Invalid astronaut type!")

        for astronaut in self.astronauts:
            if astronaut.id_number == astronaut_id_number:
                raise ValueError(f"{astronaut_id_number} has been already added!")

        if astronaut_type == "EngineerAstronaut":
            astronaut = EngineerAstronaut(astronaut_id_number, astronaut_salary)
        else:
            astronaut = ScientistAstronaut(astronaut_id_number, astronaut_salary)

        self.astronauts.append(astronaut)
        return f"{astronaut_id_number} is successfully hired as {astronaut_type}."

    def add_station(self, station_type, station_name):
        if station_type not in ["ResearchStation", "MaintenanceStation"]:
            raise ValueError("Invalid station type!")

        for station in self.stations:
            if station.name == station_name:
                raise ValueError(f"{station_name} has been already added!")

        if station_type == "ResearchStation":
            station = ResearchStation(station_name)
        else:
            station = MaintenanceStation(station_name)

        self.stations.append(station)
        return f"{station_name} is successfully added as a {station_type}."

    def assign_astronaut(self, station_name, astronaut_type):
        station = next((station for station in self.stations if station.name == station_name), None)
        astronaut = next((astronaut for astronaut in self.astronauts if astronaut.specialization == astronaut_type), None)
        if station is None:
            raise ValueError(f"Station {station_name} does not exist!")

        if astronaut is None:
            raise ValueError("No available astronauts of the type!")

        if station.capacity == 0:
            return "This station has no available capacity."

        self.astronauts.remove(astronaut)
        station.astronauts.append(astronaut)
        station.capacity -= 1

        return f"{astronaut.id_number} was assigned to {station_name}."

    def train_astronauts(self, station: BaseStation, sessions_number):
        for astronaut in station.astronauts:
            for _ in range(sessions_number):
                astronaut.train()

        total_stamina = sum(a.stamina for a in station.astronauts)

        return (
            f"{station.name} astronauts have {total_stamina} total stamina "
            f"after {sessions_number} training session/s."
        )

    def retire_astronaut(self, station: BaseStation, astronaut_id_number):
        astronaut = next((a for a in station.astronauts if a.id_number == astronaut_id_number), None)

        if astronaut is None or astronaut.stamina == 100:
            return "The retirement process was canceled."

        station.astronauts.remove(astronaut)
        station.capacity += 1

        return f"Retired astronaut {astronaut_id_number}."

    def agency_update(self, min_value: float):
        for station in self.stations:
            station.update_salaries(min_value)

        sorted_stations = sorted(self.stations, key=lambda s: (-len(s.astronauts), s.name))

        total_capacity = sum(station.capacity for station in self.stations)

        report = [
            "*Space Agency Up-to-Date Report*",
            f"Total number of available astronauts: {len(self.astronauts)}",
            f"**Stations count: {len(self.stations)}; Total available capacity: {total_capacity}**"
        ]

        for station in sorted_stations:
            report.append(station.status())

        return "\n".join(report)