
# E-Commerce Product & Order Management System

## 1. Project Overview

The E-Commerce Product & Order Management System is a console-based application developed using Python.

It helps manage products, customers, orders, inventory and sales reports. The application stores information in JSON files so that data remains available even after the program is closed.

## 2. Problem Statement

Managing products, customer details, inventory and orders manually can be time-consuming and may lead to errors.

This project provides a simple computerized solution to manage these activities efficiently.

## 3. Project Objectives

- To manage product information.
- To maintain customer records.
- To place, view, search and cancel orders.
- To automatically update product stock.
- To generate sales and inventory reports.
- To validate user inputs.
- To store data permanently using JSON files.

## 4. Features

### Product Management
- Add products.
- View products.
- Search products.
- Update product details.
- Remove products.
- View available stock.

### Customer Management
- Add customers.
- View customers.
- Search customers.
- Update customer details.
- Remove customers.

### Order Management
- Place orders.
- View orders.
- Search orders.
- Cancel orders.
- Automatically reduce stock when an order is placed.
- Restore stock when an order is cancelled.

### Reports
- Total number of products.
- Total number of customers.
- Total number of orders.
- Total sales.
- Low-stock products.

## 5. Technologies Used

- Programming Language: Python 3.11
- Code Editor: Visual Studio Code
- Data Storage: JSON
- Libraries: json, os, re

## 6. Python Concepts Used

- Variables and data types
- Conditional statements
- Loops
- Functions
- Lists and dictionaries
- Object-Oriented Programming
- Classes and objects
- Constructors
- Class methods
- Regular expressions
- File handling
- Exception handling
- Modules and imports

## 7. Project Structure

```text
ECommerce_Project/
│
├── main.py
├── models.py
├── product.py
├── customer.py
├── order.py
├── reports.py
├── storage.py
├── validation.py
├── README.md
│
└── data/
    ├── products.json
    ├── customers.json
    └── orders.json
```

## 8. Module Responsibilities

### main.py
- Displays the main menu.
- Controls navigation between modules.
- Starts the application.

### models.py
- Defines Product, Customer and Order classes.
- Contains constructors and object conversion methods.

### product.py
- Handles product operations.
- Adds, views, searches, updates and removes products.
- Displays available stock.

### customer.py
- Handles customer operations.
- Adds, views, searches, updates and removes customers.
- Validates email addresses and phone numbers.

### order.py
- Handles order operations.
- Places, views, searches and cancels orders.
- Updates product stock during order operations.

### reports.py
- Generates product, customer, order and sales reports.
- Displays low-stock products.

### storage.py
- Saves data into JSON files.
- Loads data from JSON files.
- Handles file-related errors and invalid JSON data.

### validation.py
- Contains regular expression validation functions.
- Validates email addresses, phone numbers and IDs.

## 9. Classes and Their Responsibilities

### Product Class

**Attributes:**
- product_id
- name
- category
- price
- quantity

**Methods:**
- __init__(): Initializes product details.
- to_dict(): Converts the product object into a dictionary.
- from_dict(): Creates a Product object from dictionary data.

### Customer Class

**Attributes:**
- customer_id
- name
- email
- phone

**Methods:**
- __init__(): Initializes customer details.
- to_dict(): Converts the customer object into a dictionary.
- from_dict(): Creates a Customer object from dictionary data.

### Order Class

**Attributes:**
- order_id
- customer_id
- product_id
- quantity
- total_amount
- status

**Methods:**
- __init__(): Initializes order details.
- to_dict(): Converts the order object into a dictionary.
- from_dict(): Creates an Order object from dictionary data.

All three classes are defined in models.py.

## 10. Application Workflow

1. The application starts from main.py.
2. The main menu is displayed.
3. The user selects Product Management, Customer Management, Order Management or Reports.
4. The selected module performs the requested operation.
5. Data is loaded from the corresponding JSON file.
6. Input validation is performed where required.
7. Updated data is saved into JSON files.
8. The user can return to the main menu or exit the application.

## 11. Business Rules

- Product IDs must be unique.
- Customer IDs must be unique.
- Order IDs must be unique.
- Product prices cannot be negative.
- Product stock cannot be negative.
- Customer email addresses must follow a valid format.
- Customer phone numbers must contain a valid 10-digit Indian mobile number.
- Orders can only be placed for existing customers and products.
- Order quantity must be greater than zero.
- Orders cannot exceed available stock.
- Placing an order decreases product stock.
- Cancelling an order restores the ordered quantity to stock.
- An already cancelled order cannot be cancelled again.

## 12. Validation and Exception Handling

The project uses regular expressions to validate:

| Field | Validation format | Example |
|---|---|---|
| Email | Valid email format | rahul@gmail.com |
| Phone | 10-digit Indian mobile number | 9876543210 |
| Product ID | P followed by 3 digits | P101 |
| Customer ID | C followed by 3 digits | C101 |
| Order ID | O followed by 3 digits | O101 |

Exception handling is used to manage:

- Invalid numeric inputs.
- Negative prices and stock.
- Invalid order quantities.
- Insufficient stock.
- Missing JSON files.
- Corrupted JSON data.
- File reading and writing errors.

## 13. File Handling and Data Storage

The project uses JSON files for permanent data storage.

- products.json stores product information.
- customers.json stores customer information.
- orders.json stores order information.

The storage.py module contains save_data() and load_data() functions.

Data is loaded when required and saved whenever records are added, updated, removed or orders are cancelled.

## 14. How to Run the Project

**Requirements:**
- Python 3.11 or later.
- Visual Studio Code or another Python editor.

**Steps:**

1. Install Python.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Select the required option from the main menu.

No external Python packages are required.

## 15. Testing

The following test cases are used to check the application.

| Test Case | Expected Result |
|---|---|
| Add a valid product | Product added successfully |
| Add duplicate Product ID | Duplicate ID rejected |
| Enter invalid Product ID | Invalid ID rejected |
| Enter negative product price | Negative price rejected |
| Add a valid customer | Customer added successfully |
| Enter invalid email | Invalid email rejected |
| Enter invalid phone number | Invalid phone rejected |
| Enter invalid Customer ID | Invalid ID rejected |
| Place a valid order | Order placed successfully |
| Enter zero order quantity | Quantity rejected |
| Order more than available stock | Insufficient stock message |
| Enter duplicate Order ID | Duplicate ID rejected |
| Cancel an order | Stock restored |
| Select invalid menu option | Invalid choice message |
| Restart the application | Previously saved data remains available |

## 16. Sample Application Output

```text
======================================
     E-COMMERCE MANAGEMENT SYSTEM
======================================
1. Product Management
2. Customer Management
3. Order Management
4. Reports
5. Exit

Enter your choice:
```

## 17. Conclusion

The E-Commerce Product & Order Management System provides a simple and efficient way to manage products, customers, orders and inventory using Python.

The project demonstrates practical applications of Python programming, Object-Oriented Programming, file handling, regular expressions, exception handling and modular programming.

It also helps understand how a basic e-commerce management application works.

## 18. Future Enhancements

- Add a graphical user interface.
- Add customer login and authentication.
- Integrate a database such as MySQL or SQLite.
- Add product categories and advanced search filters.
- Generate downloadable sales reports.
- Add online payment integration.

## 19. Team Contributions

Add your actual team details below.

| Team Member | Contribution |
|---|---|
| Member 1 | Add actual contribution |
| Member 2 | Add actual contribution |
| Member 3 | Add actual contribution |

All team members should understand the complete project and be able to explain its functionality and code.

---

**Project Title:** E-Commerce Product & Order Management System

**Language:** Python

**Project Type:** Console-Based Application

**Data Storage:** JSON
