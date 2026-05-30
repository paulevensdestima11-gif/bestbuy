class Product:
    """Represents a product available for purchase in the store."""
    def __init__(self, name, price, quantity):
        """Initialize a product with a name, price, and quantity."""
        if name == "":
            raise ValueError("Please enter a Name")
        self._name = name

        if price <= 0:
            raise ValueError("Please enter a valid number")
        self._price = price

        if quantity < 0:
            raise ValueError("Please enter a valid number ")
        self._quantity = quantity

        self._active = quantity > 0


    def get_quantity(self):
        """Return the current quantity of the product."""
        return self._quantity


    def set_quantity(self, quantity):
        """Set the product quantity and deactivate if it reaches zero."""
        self._quantity = quantity
        if self._quantity == 0:
            self.deactivate()


    def is_active(self):
        """Return True if the product is active, otherwise False."""
        return self._active


    def activate(self):
        """Mark the product as active."""
        self._active = True


    def deactivate(self):
        """Mark the product as inactive."""
        self._active = False


    def show(self):
        """Return a formatted string describing the product."""
        return (f"{self._name}, Price: {self._price}, Quantity: {self._quantity}")


    def buy(self, quantity):
        """Purchase a quantity of the product and return the total price."""

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if quantity > self._quantity:
            raise ValueError(
                f"Only {self._quantity} items available in stock."
            )

        self.set_quantity(self._quantity - quantity)

        return self._price * quantity







