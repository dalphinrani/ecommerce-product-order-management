
from storage import save_data, load_data
from models import Customer
from validation import (
    validate_email,
    validate_phone,
    validate_customer_id
)

CUSTOMER_FILE = "customers.json"


def add_customer():
    customers = load_data(CUSTOMER_FILE)

    customer_id = input("Enter Customer ID: ")

    if not validate_customer_id(customer_id):
        print("Invalid Customer ID! Use format C101 (C followed by 3 digits).")
        return

    for customer in customers:
        if customer["customer_id"] == customer_id:
            print("Customer ID already exists!")
            return

    name = input("Enter Customer Name: ")
    email = input("Enter Email: ")

    if not validate_email(email):
        print("Invalid email format!")
        return

    phone = input("Enter Phone Number: ")

    if not validate_phone(phone):
        print("Invalid phone number! Enter a valid 10-digit Indian mobile number.")
        return

    customer = Customer(customer_id, name, email, phone)

    customers.append(customer.to_dict())
    save_data(CUSTOMER_FILE, customers)

    print("Customer added successfully!")


def view_customers():
    customers = [
        Customer.from_dict(customer)
        for customer in load_data(CUSTOMER_FILE)
    ]

    if not customers:
        print("No customers available!")
        return

    print("\n===== CUSTOMER DETAILS =====")

    for customer in customers:
        print("-------------------------")
        print("Customer ID:", customer.customer_id)
        print("Name:", customer.name)
        print("Email:", customer.email)
        print("Phone:", customer.phone)


def search_customer():
    customers = [
        Customer.from_dict(customer)
        for customer in load_data(CUSTOMER_FILE)
    ]

    search_id = input("Enter Customer ID: ")

    for customer in customers:
        if customer.customer_id == search_id:
            print("\nCustomer Found!")
            print(customer.to_dict())
            return

    print("Customer not found!")


def update_customer():
    customers = load_data(CUSTOMER_FILE)

    update_id = input("Enter Customer ID to update: ")

    for customer in customers:
        if customer["customer_id"] == update_id:

            updated_customer = Customer.from_dict(customer)

            print("1. Update Name")
            print("2. Update Email")
            print("3. Update Phone")

            choice = input("Enter your choice: ")

            if choice == "1":
                updated_customer.name = input("Enter New Name: ")

            elif choice == "2":
                email = input("Enter New Email: ")

                if not validate_email(email):
                    print("Invalid email format!")
                    return

                updated_customer.email = email

            elif choice == "3":
                phone = input("Enter New Phone: ")

                if not validate_phone(phone):
                    print("Invalid phone number!")
                    return

                updated_customer.phone = phone

            else:
                print("Invalid choice!")
                return

            customers[customers.index(customer)] = updated_customer.to_dict()

            save_data(CUSTOMER_FILE, customers)
            print("Customer updated successfully!")
            return

    print("Customer not found!")


def remove_customer():
    customers = load_data(CUSTOMER_FILE)

    remove_id = input("Enter Customer ID to remove: ")

    for customer in customers:
        if customer["customer_id"] == remove_id:
            customers.remove(customer)
            save_data(CUSTOMER_FILE, customers)
            print("Customer removed successfully!")
            return

    print("Customer not found!")


def customer_menu():
    while True:
        print("\n===== CUSTOMER MANAGEMENT =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Remove Customer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            update_customer()
        elif choice == "5":
            remove_customer()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")
