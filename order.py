
from storage import save_data, load_data
from models import Order
from validation import validate_order_id

ORDER_FILE = "orders.json"
PRODUCT_FILE = "products.json"
CUSTOMER_FILE = "customers.json"


def place_order():
    products = load_data(PRODUCT_FILE)
    orders = load_data(ORDER_FILE)
    customers = load_data(CUSTOMER_FILE)

    if not customers:
        print("Please add a customer before placing an order!")
        return

    if not products:
        print("No products available!")
        return

    customer_id = input("Enter Customer ID: ")

    customer = None

    for item in customers:
        if item["customer_id"] == customer_id:
            customer = item
            break

    if customer is None:
        print("Customer not found!")
        return

    product_id = input("Enter Product ID: ")

    product = None

    for item in products:
        if item["product_id"] == product_id:
            product = item
            break

    if product is None:
        print("Product not found!")
        return

    try:
        quantity = int(input("Enter Order Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        if quantity > product["quantity"]:
            print("Insufficient stock!")
            return

    except ValueError:
        print("Enter a valid quantity!")
        return

    order_id = input("Enter Order ID: ")

    if not validate_order_id(order_id):
        print("Invalid Order ID! Use format O101 (O followed by 3 digits).")
        return

    for order in orders:
        if order["order_id"] == order_id:
            print("Order ID already exists!")
            return

    total = product["price"] * quantity

    order = Order(
        order_id,
        customer_id,
        product_id,
        quantity,
        total,
        "Placed"
    )

    orders.append(order.to_dict())

    product["quantity"] -= quantity

    save_data(ORDER_FILE, orders)
    save_data(PRODUCT_FILE, products)

    print("Order placed successfully!")
    print("Total Amount:", total)


def view_orders():
    orders = [
        Order.from_dict(order)
        for order in load_data(ORDER_FILE)
    ]

    if not orders:
        print("No orders available!")
        return

    print("\n===== ORDER DETAILS =====")

    for order in orders:
        print("-------------------------")
        print("Order ID:", order.order_id)
        print("Customer ID:", order.customer_id)
        print("Product ID:", order.product_id)
        print("Quantity:", order.quantity)
        print("Total Amount:", order.total_amount)
        print("Status:", order.status)


def search_order():
    orders = [
        Order.from_dict(order)
        for order in load_data(ORDER_FILE)
    ]

    search_id = input("Enter Order ID: ")

    for order in orders:
        if order.order_id == search_id:
            print("\nOrder Found!")
            print(order.to_dict())
            return

    print("Order not found!")


def cancel_order():
    orders = load_data(ORDER_FILE)
    products = load_data(PRODUCT_FILE)

    cancel_id = input("Enter Order ID to cancel: ")

    for order_data in orders:
        if order_data["order_id"] == cancel_id:

            order = Order.from_dict(order_data)

            if order.status == "Cancelled":
                print("This order is already cancelled!")
                return

            for product in products:
                if product["product_id"] == order.product_id:
                    product["quantity"] += order.quantity
                    break

            order.status = "Cancelled"

            orders[orders.index(order_data)] = order.to_dict()

            save_data(ORDER_FILE, orders)
            save_data(PRODUCT_FILE, products)

            print("Order cancelled successfully!")
            return

    print("Order not found!")


def order_menu():
    while True:
        print("\n===== ORDER MANAGEMENT =====")
        print("1. Place Order")
        print("2. View Orders")
        print("3. Search Order")
        print("4. Cancel Order")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            place_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            search_order()
        elif choice == "4":
            cancel_order()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")
