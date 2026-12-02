
from storage import save_data, load_data
from models import Product
from validation import validate_product_id

PRODUCT_FILE = "products.json"


def add_product():
    products = load_data(PRODUCT_FILE)

    product_id = input("Enter Product ID: ")

    if not validate_product_id(product_id):
        print("Invalid Product ID! Use format P101 (P followed by 3 digits).")
        return

    for product in products:
        if product["product_id"] == product_id:
            print("Product ID already exists!")
            return

    name = input("Enter Product Name: ")
    category = input("Enter Category: ")

    try:
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Stock Quantity: "))

        if price < 0 or quantity < 0:
            print("Price and stock cannot be negative!")
            return

    except ValueError:
        print("Enter valid numeric values!")
        return

    product = Product(product_id, name, category, price, quantity)

    products.append(product.to_dict())
    save_data(PRODUCT_FILE, products)

    print("Product added successfully!")


def view_products():
    products = [
        Product.from_dict(product)
        for product in load_data(PRODUCT_FILE)
    ]

    if not products:
        print("No products available!")
        return

    print("\n===== PRODUCT DETAILS =====")

    for product in products:
        print("-------------------------")
        print("Product ID:", product.product_id)
        print("Name:", product.name)
        print("Category:", product.category)
        print("Price:", product.price)
        print("Stock:", product.quantity)


def search_product():
    products = [
        Product.from_dict(product)
        for product in load_data(PRODUCT_FILE)
    ]

    search_id = input("Enter Product ID to search: ")

    for product in products:
        if product.product_id == search_id:
            print("\nProduct Found!")
            print(product.to_dict())
            return

    print("Product not found!")


def update_product():
    products = load_data(PRODUCT_FILE)

    update_id = input("Enter Product ID to update: ")

    for product in products:
        if product["product_id"] == update_id:

            print("1. Update Name")
            print("2. Update Category")
            print("3. Update Price")
            print("4. Update Stock")

            choice = input("Enter your choice: ")

            updated_product = Product.from_dict(product)

            if choice == "1":
                updated_product.name = input("Enter New Name: ")

            elif choice == "2":
                updated_product.category = input("Enter New Category: ")

            elif choice == "3":
                try:
                    price = float(input("Enter New Price: "))

                    if price < 0:
                        print("Price cannot be negative!")
                        return

                    updated_product.price = price

                except ValueError:
                    print("Invalid price!")
                    return

            elif choice == "4":
                try:
                    quantity = int(input("Enter New Stock: "))

                    if quantity < 0:
                        print("Stock cannot be negative!")
                        return

                    updated_product.quantity = quantity

                except ValueError:
                    print("Invalid quantity!")
                    return

            else:
                print("Invalid choice!")
                return

            products[products.index(product)] = updated_product.to_dict()

            save_data(PRODUCT_FILE, products)
            print("Product updated successfully!")
            return

    print("Product not found!")


def remove_product():
    products = load_data(PRODUCT_FILE)

    remove_id = input("Enter Product ID to remove: ")

    for product in products:
        if product["product_id"] == remove_id:
            products.remove(product)
            save_data(PRODUCT_FILE, products)
            print("Product removed successfully!")
            return

    print("Product not found!")


def view_stock():
    products = [
        Product.from_dict(product)
        for product in load_data(PRODUCT_FILE)
    ]

    if not products:
        print("No products available!")
        return

    print("\n===== PRODUCT STOCK =====")

    for product in products:
        print(
            product.product_id,
            "-",
            product.name,
            "- Stock:",
            product.quantity
        )


def product_menu():
    while True:
        print("\n===== PRODUCT MANAGEMENT =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Remove Product")
        print("6. View Stock")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            remove_product()
        elif choice == "6":
            view_stock()
        elif choice == "7":
            break
        else:
            print("Invalid choice!")
