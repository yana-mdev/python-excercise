
from abc import ABC, abstractmethod


class Computer(ABC):
    def __init__(self, manufacturer: str, model: str):
        self.manufacturer = manufacturer
        self.model = model
        self.processor = None
        self.ram = None
        self.price = 0

    @property
    def manufacturer(self):
        return self.__manufacturer

    @manufacturer.setter
    def manufacturer(self, value):
        if not isinstance(value, str) or value.strip() == "":
            raise ValueError("Manufacturer name cannot be empty.")
        self.__manufacturer = value

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, value):
        if not isinstance(value, str) or value.strip() == "":
            raise ValueError("Model name cannot be empty.")
        self.__model = value

    @property
    @abstractmethod
    def available_processors(self) -> dict:
        pass

    @property
    @abstractmethod
    def max_ram(self) -> int:
        pass

    @property
    @abstractmethod
    def computer_type(self) -> str:
        pass

    @property
    def valid_ram(self) -> list:
        return [2 ** i for i in range(1, self.max_ram.bit_length())]

    def configure_computer(self, processor: str, ram: int):
        if processor not in self.available_processors:
            raise ValueError(
                f"{processor} is not compatible with "
                f"{self.computer_type} {self.manufacturer} {self.model}!"
            )

        if (not isinstance(ram, int) or isinstance(ram, bool)
                or ram not in self.valid_ram):
            raise ValueError(
                f"{ram}GB RAM is not compatible with "
                f"{self.computer_type} {self.manufacturer} {self.model}!"
            )

        processor_price = self.available_processors[processor]
        ram_price = ram.bit_length() - 1

        self.processor = processor
        self.ram = ram
        self.price = processor_price + ram_price * 100

        return (
            f"Created {self.manufacturer} {self.model} with "
            f"{self.processor} and {self.ram}GB RAM for {self.price}$."
        )

    def __repr__(self):
        return (
            f"{self.manufacturer} {self.model} with "
            f"{self.processor} and {self.ram}GB RAM"
        )
