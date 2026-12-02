
from product import product_menu
from customer import customer_menu
from order import order_menu
from reports import show_reports


def main():

    while True:

        print("\n======================================")
        print("     E-COMMERCE MANAGEMENT SYSTEM")
        print("======================================")

        print("1. Product Management")
        print("2. Customer Management")
        print("3. Order Management")
        print("4. Reports")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            product_menu()

        elif choice == "2":
            customer_menu()

        elif choice == "3":
            order_menu()

        elif choice == "4":
            show_reports()

        elif choice == "5":
            print("Thank you for using our system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
