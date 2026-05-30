import products
import store


product_list = [
    products.Product("MacBook Air M2", price=1450, quantity=100),
    products.Product(
        "Bose QuietComfort Earbuds",
        price=250,
        quantity=500,
    ),
    products.Product("Google Pixel 7", price=500, quantity=250),
]

best_buy = store.Store(product_list)


def display_menu():
    """Display the store menu."""
    print("\nStore Menu")
    print("1. List all products in store")
    print("2. Show total amount in store")
    print("3. Make an order")
    print("4. Quit")


def display_products(products_list):
    """Display all available products."""
    print("\n------ Products ------")

    for index, product in enumerate(products_list, start=1):
        print(f"{index}. {product.show()}")


def list_products(store_obj):
    """Display all active products."""
    products_list = store_obj.get_all_products()
    display_products(products_list)


def show_total_quantity(store_obj):
    """Display the total quantity of products in the store."""
    total_quantity = store_obj.get_total_quantity()
    print(f"\nTotal amount in store: {total_quantity}")


def make_order(store_obj):
    """Process a customer order."""
    shopping_list = []

    products_list = store_obj.get_all_products()
    display_products(products_list)

    while True:
        product_choice = input(
            "\nWhich product # do you want? "
            "(press Enter to finish order): "
        )

        if product_choice == "":
            break

        if not product_choice.isdigit():
            print("Please enter a valid product number.")
            continue

        product_index = int(product_choice) - 1

        if (
            product_index < 0
            or product_index >= len(products_list)
        ):
            print("Product number out of range.")
            continue

        quantity_input = input("What amount do you want? ")

        if not quantity_input.isdigit():
            print("Please enter a valid quantity.")
            continue

        quantity = int(quantity_input)

        selected_product = products_list[product_index]

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        if quantity > selected_product.get_quantity():
            print(
                f"Only {selected_product.get_quantity()} "
                f"items available in stock."
            )
            continue

        shopping_list.append(
            (selected_product, quantity)
        )

    try:
        total_price = store_obj.order(shopping_list)

        print(
            f"\nOrder made! "
            f"Total payment: ${total_price}"
        )

    except ValueError as error:
        print(f"\nError: {error}")


def start(store_obj):
    """Run the store's command-line interface."""
    while True:
        display_menu()

        choice = input("Please choose a number: ")

        if choice == "1":
            list_products(store_obj)

        elif choice == "2":
            show_total_quantity(store_obj)

        elif choice == "3":
            make_order(store_obj)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    start(best_buy)