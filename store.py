import products

class Store:
    def __init__(self, products):
        self._products = products

    def add_product(self, product):
        self._products.append(product)

    def remove_product(self, product):
        self._products.remove(product)

    def get_total_quantity(self):
        total = 0
        for product in self._products:
            total += product.get_quantity()
        return total

    def get_all_products(self):
        result = []
        for product in self._products:
            if product.is_active():
                result.append(product)
        return result

    def order(self, shopping_list):
        total = 0
        for product in shopping_list:
            product, quantity = product
            total += product.buy(quantity)
        return total


product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                products.Product("Google Pixel 7", price=500, quantity=250),
               ]

best_buy = Store(product_list)
products = best_buy.get_all_products()
print(best_buy.get_total_quantity())
print(best_buy.order([(products[0], 1), (products[1], 2)]))