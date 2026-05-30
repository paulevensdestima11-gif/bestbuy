import products

class Store:
    """Represents a store that manages a collection of products."""

    def __init__(self, products):
        """Initialize the store with a list of products."""
        self._products = products


    def add_product(self, product):
        """Add a product to the store."""
        self._products.append(product)


    def remove_product(self, product):
        """Remove a product to the store."""
        self._products.remove(product)


    def get_total_quantity(self):
        """Return the total quantity of all products in the store."""
        total = 0
        for product in self._products:
            total += product.get_quantity()
        return total


    def get_all_products(self):
        """Return a list of all active products."""
        result = []
        for product in self._products:
            if product.is_active():
                result.append(product)
        return result


    def order(self, shopping_list):
        """Process an order and return the total cost."""
        total = 0
        for product in shopping_list:
            product, quantity = product
            total += product.buy(quantity)
        return total


