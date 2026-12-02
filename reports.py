
from storage import load_data


def show_reports():
    products = load_data("products.json")
    customers = load_data("customers.json")
    orders = load_data("orders.json")

    print("\n================================")
    print("       BUSINESS REPORTS")
    print("================================")

    print("Total Products:", len(products))
    print("Total Customers:", len(customers))
    print("Total Orders:", len(orders))

    total_sales = 0

    for order in orders:
        if order["status"] == "Placed":
            total_sales += order["total_amount"]

    print("Total Sales Amount:", total_sales)

    print("\n===== LOW STOCK PRODUCTS =====")

    low_stock_found = False

    for product in products:
        if product["quantity"] <= 5:
            print(
                product["product_id"],
                "-",
                product["name"],
                "- Stock:",
                product["quantity"]
            )
            low_stock_found = True

    if not low_stock_found:
        print("No low-stock products!")

    print("\n===== SALES REPORT =====")

    if not orders:
        print("No orders available!")

    else:
        for order in orders:
            print("-------------------------")
            print("Order ID:", order["order_id"])
            print("Customer ID:", order["customer_id"])
            print("Total Amount:", order["total_amount"])
            print("Status:", order["status"])
