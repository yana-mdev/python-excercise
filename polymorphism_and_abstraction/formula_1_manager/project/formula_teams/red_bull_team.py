from project3.formula_teams.formula_team import FormulaTeam


class RedBullTeam(FormulaTeam):
    @property
    def expenses(self):
        return 250000

    @property
    def sponsors(self):
        return {"Oracle": {1: 1_500_000, 2: 800_000}, "Honda": {8: 20_000, 10: 10_000}}
