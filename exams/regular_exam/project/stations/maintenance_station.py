from project.astronauts.engineer_astronaut import EngineerAstronaut
from project.astronauts.scientist_astronaut import ScientistAstronaut
from project.stations.base_station import BaseStation


class MaintenanceStation(BaseStation):
    INITIAL_AVAILABLE_CAPACITY = 3

    def __init__(self, name):
        super().__init__(name, self.INITIAL_AVAILABLE_CAPACITY)

    def update_salaries(self, min_value):
        for astronaut in self.astronauts:
            if isinstance(astronaut, EngineerAstronaut) and astronaut.salary <= min_value:
                astronaut.salary += 3000.0
