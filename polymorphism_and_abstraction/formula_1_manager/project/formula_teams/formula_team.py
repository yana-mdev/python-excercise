from abc import ABC, abstractmethod


class FormulaTeam(ABC):
    BUDGET_NEEDED = 1000000

    def __init__(self, budget):
        self.budget = budget

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        if value < self.BUDGET_NEEDED:
            raise ValueError("F1 is an expensive sport, find more sponsors!")
        self.__budget = value

    @property
    @abstractmethod
    def expenses(self):
        pass

    @property
    @abstractmethod
    def sponsors(self) -> dict:
        pass

    def calculate_revenue_after_race(self, race_pos):
            expenses = self.expenses
            sponsors = self.sponsors

            revenue = 0
            for sponsor in sponsors.values():
                for position, money in sponsor.items():
                    if race_pos <= position:
                        revenue += money
                        break
            revenue -= expenses
            self.budget += revenue
            return f"The revenue after the race is {revenue}$. Current budget {self.budget}$"
