
import re


# Email Validation
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


# Indian Mobile Number Validation
def validate_phone(phone):
    pattern = r'^[6-9]\d{9}$'
    return bool(re.match(pattern, phone))


# Product ID Validation
def validate_product_id(product_id):
    pattern = r'^P\d{3}$'
    return bool(re.match(pattern, product_id))


# Customer ID Validation
def validate_customer_id(customer_id):
    pattern = r'^C\d{3}$'
    return bool(re.match(pattern, customer_id))


# Order ID Validation
def validate_order_id(order_id):
    pattern = r'^O\d{3}$'
    return bool(re.match(pattern, order_id))
