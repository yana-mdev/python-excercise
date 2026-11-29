import calendar

class DVD:
    def __init__(self, name, id_, creation_year, creation_month, age_restriction):
        self.name = name
        self.id = id_
        self.creation_year = creation_year
        self.creation_month = creation_month
        self.age_restriction = age_restriction
        self.is_rented = False

    @classmethod
    def from_date(cls, id_, name, date, age_restriction):
        _, month, year = date.split('.')
        month_name = calendar.month_name[int(month)]
        return cls(name, id_, int(year), month_name, age_restriction)

    def __repr__(self):
        return f"{self.id}: {self.name} ({self.creation_month} {self.creation_year}) has age restriction {self.age_restriction}. Status: {'rented' if self.is_rented else 'not rented'}"