from project.astronauts.scientist_astronaut import ScientistAstronaut
from project.stations.base_station import BaseStation


class ResearchStation(BaseStation):
    INITIAL_AVAILABLE_CAPACITY = 5
    def __init__(self, name):
        super().__init__(name, self.INITIAL_AVAILABLE_CAPACITY)

    def update_salaries(self, min_value):
        for astronaut in self.astronauts:
            if isinstance(astronaut, ScientistAstronaut) and astronaut.salary <= min_value:
                astronaut.salary += 5000.0
