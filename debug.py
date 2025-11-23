#!/usr/bin/env python3
"""Debug file to test the Coffee Shop domain model interactively"""

from customer import Customer
from coffee import Coffee
from order import Order

# Create customers
customer1 = Customer("Alice")
customer2 = Customer("Bob")
customer3 = Customer("Charlie")

# Create coffees
latte = Coffee("Latte")
espresso = Coffee("Espresso")
cappuccino = Coffee("Cappuccino")

# Create orders using the create_order method
order1 = customer1.create_order(latte, 5.0)
order2 = customer1.create_order(espresso, 3.5)
order3 = customer2.create_order(latte, 5.5)
order4 = customer2.create_order(latte, 6.0)
order5 = customer3.create_order(cappuccino, 4.5)
order6 = customer1.create_order(latte, 5.25)

# Test Customer methods
print("=" * 50)
print("CUSTOMER TESTS")
print("=" * 50)
print(f"Customer 1 name: {customer1.name}")
print(f"Customer 1 orders: {len(customer1.orders())} orders")
print(f"Customer 1 coffees: {[coffee.name for coffee in customer1.coffees()]}")

print("\n" + "=" * 50)
print("COFFEE TESTS")
print("=" * 50)
print(f"Latte orders: {latte.num_orders()} orders")
print(f"Latte average price: ${latte.average_price():.2f}")
print(f"Latte customers: {[customer.name for customer in latte.customers()]}")

print("\n" + "=" * 50)
print("ORDER TESTS")
print("=" * 50)
print(f"Order 1 - Customer: {order1.customer.name}, Coffee: {order1.coffee.name}, Price: ${order1.price}")

print("\n" + "=" * 50)
print("MOST AFICIONADO TEST")
print("=" * 50)
most_aficionado = Customer.most_aficionado(latte)
if most_aficionado:
    print(f"The customer who spent most on Latte: {most_aficionado.name}")
    total_spent = sum(order.price for order in latte.orders() if order.customer == most_aficionado)
    print(f"Total spent on Latte: ${total_spent:.2f}")

# Test validation
print("\n" + "=" * 50)
print("VALIDATION TESTS")
print("=" * 50)
try:
    invalid_customer = Customer("")
except ValueError as e:
    print(f"✓ Caught error for empty name: {e}")

try:
    invalid_customer = Customer("ThisNameIsTooLongForCustomer")
except ValueError as e:
    print(f"✓ Caught error for long name: {e}")

try:
    invalid_coffee = Coffee("Ab")
except ValueError as e:
    print(f"✓ Caught error for short coffee name: {e}")

try:
    invalid_order = Order(customer1, latte, 15.0)
except ValueError as e:
    print(f"✓ Caught error for invalid price: {e}")

print("\n" + "=" * 50)
print("ALL TESTS COMPLETED!")
print("=" * 50)