from project.stores.base_store import BaseStore


class FurnitureStore(BaseStore):
        INITIAL_CAPACITY = 50
        STORE_TYPE = "FurnitureStore"

        def __init__(self, name, location):
            super().__init__(name, location, self.INITIAL_CAPACITY)

        @property
        def store_type(self):
            return self.STORE_TYPE

        @property
        def stats_title(self):
            return "**Furniture for sale:"