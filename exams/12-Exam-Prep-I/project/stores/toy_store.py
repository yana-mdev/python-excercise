from project.stores.base_store import BaseStore


class ToyStore(BaseStore):
    INITIAL_CAPACITY = 100
    STORE_TYPE = "ToyStore"
    def __init__(self, name, location):
        super().__init__(name, location, self.INITIAL_CAPACITY)

    @property
    def store_type(self):
        return self.STORE_TYPE

    @property
    def stats_title(self):
        return "**Toys for sale:"