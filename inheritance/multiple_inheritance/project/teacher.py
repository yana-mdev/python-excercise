from project3.person import Person
from project3.employee import Employee


class Teacher(Person, Employee):
    def __init__(self):
        pass

    def teach(self):
        return "teaching..."