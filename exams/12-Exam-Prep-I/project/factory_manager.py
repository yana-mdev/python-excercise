from project.products.base_product import BaseProduct
from project.products.chair import Chair
from project.products.hobby_horse import HobbyHorse
from project.stores.base_store import BaseStore
from project.stores.furniture_store import FurnitureStore
from project.stores.toy_store import ToyStore


class FactoryManager:
    def __init__(self, name):
        self.name = name
        self.income = 0.0
        self.products: list[BaseProduct] = []
        self.stores: list[BaseStore] = []

    def produce_item(self, product_type, model, price):
        product_class = {"Chair": Chair, "HobbyHorse": HobbyHorse}.get(product_type)
        if product_class is None:
            raise Exception("Invalid product type!")

        product = product_class(model, price)

        self.products.append(product)
        return f"A product of sub-type {product.sub_type} was produced."

    def register_new_store(self, store_type, name, location):
        store_class = {"FurnitureStore": FurnitureStore, "ToyStore": ToyStore}.get(store_type)
        if store_class is None:
            raise Exception(f"{store_type} is an invalid type of store!")

        store = store_class(name, location)
        self.stores.append(store)
        return f"A new {store_type} was successfully registered."

    def sell_products_to_store(self, store: BaseStore, *products: BaseProduct):
        if store.capacity < len(products):
            return f"Store {store.name} has no capacity for this purchase."

        filtered_products = [
            product for product in products
            if (
                    (store.store_type == "FurnitureStore" and product.sub_type == "Furniture")
                    or
                    (store.store_type == "ToyStore" and product.sub_type == "Toys")
            )
        ]

        if not filtered_products:
            return "Products do not match in type. Nothing sold."

        for product in filtered_products:
            store.products.append(product)
            self.products.remove(product)
            store.capacity -= 1
            self.income += product.price

        return f"Store {store.name} successfully purchased {len(filtered_products)} items."

    def unregister_store(self, store_name):
        store = next((store for store in self.stores if store.name == store_name), None)
        if store is None:
            raise Exception("No such store!")

        if store.products:
            return "The store is still having products in stock! Unregistering is inadvisable."

        self.stores.remove(store)
        return f"Successfully unregistered store {store_name}, location: {store.location}."

    def discount_products(self, product_model):
        discounted_products = [product for product in self.products if product.model == product_model]
        for product in discounted_products:
            product.discount()
        return f"Discount applied to {len(discounted_products)} products with model: {product_model}"

    def request_store_stats(self, store_name):
        store = next((store for store in self.stores if store.name == store_name), None)
        if store is None:
            return "There is no store registered under this name!"
        return store.store_stats()

    def statistics(self):
        total_price = 0
        products_count = {}
        for product in self.products:
            products_count[product.model] = products_count.get(product.model, 0) + 1
            total_price += product.price

        stats = [
            f"Factory: {self.name}",
            f"Income: {self.income:.2f}",
            f"***Products Statistics***",
            f"Unsold Products: {len(self.products)}. Total net price: {total_price:.2f}"
        ]

        for model in sorted(products_count.keys()):
            stats.append(f"{model}: {products_count[model]}")

        stats.append(f"***Partner Stores: {len(self.stores)}***")
        for store in sorted(self.stores, key=lambda x: x.name):
            stats.append(f"{store.name}")

        return "\n".join(stats)








