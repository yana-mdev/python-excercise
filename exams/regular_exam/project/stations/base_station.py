from abc import ABC, abstractmethod

from project.astronauts.base_astronaut import BaseAstronaut


class BaseStation(ABC):
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.astronauts: list[BaseAstronaut] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value or not all(char.isalnum() or char == '-' for char in value):
            raise ValueError("Station names can contain only letters, numbers, and hyphens!")
        self.__name = value

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value < 0:
            raise ValueError("A station cannot have a negative capacity!")
        self.__capacity = value

    def calculate_total_salaries(self):
        total_salaries = 0
        for astronaut in self.astronauts:
            total_salaries += astronaut.salary

        return f"{total_salaries:.2f}"

    def status(self):
        astronauts = " #".join(sorted(astronaut.id_number for astronaut in self.astronauts))

        if not astronauts:
            astronauts = "N/A"

        return (
            f"Station name: {self.name}; "
            f"Astronauts: {astronauts}; "
            f"Total salaries: {self.calculate_total_salaries()}"
        )

    @abstractmethod
    def update_salaries(self, min_value):
        pass


