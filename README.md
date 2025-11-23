# Coffee Shop Domain Model

## Description
A Python application modeling a Coffee Shop domain with three main entities: Customer, Coffee, and Order. This project demonstrates object-oriented programming principles including class design, object relationships, validation, and aggregate methods.

## Domain Model
The application consists of three main classes with the following relationships:
- A `Customer` can place many `Orders`
- A `Coffee` can have many `Orders`
- An `Order` belongs to one `Customer` and one `Coffee`
- `Customer` and `Coffee` have a many-to-many relationship through `Order`

## Features
- **Customer Management**: Create customers with validated names (1-15 characters)
- **Coffee Catalog**: Define coffee types with validated names (minimum 3 characters)
- **Order Processing**: Create orders with price validation (1.0-10.0)
- **Aggregate Methods**: 
  - Calculate average price per coffee
  - Track number of orders
  - Find top spending customer per coffee
- **Relationship Methods**: Track customers per coffee and coffees per customer

## Installation

### Prerequisites
- Python 3.8+
- pipenv

### Setup
1. Clone the repository
2. Navigate to the project directory:
```bash
cd coffee_shop
```

3. Install dependencies:
```bash
pipenv install
```

4. Activate virtual environment:
```bash
pipenv shell
```

5. Install testing dependencies:
```bash
pipenv install pytest
```

## Usage

### Basic Example
```python
from customer import Customer
from coffee import Coffee

# Create a customer
customer = Customer("Alice")

# Create a coffee
latte = Coffee("Latte")

# Place an order
order = customer.create_order(latte, 5.0)

# Check customer's orders
print(customer.orders())  # [<Order object>]

# Check coffee statistics
print(latte.num_orders())  # 1
print(latte.average_price())  # 5.0
```

### Running the Debug Script
```bash
python debug.py
```

## Testing
Run all tests:
```bash
pytest
```

Run tests with verbose output:
```bash
pytest -v
```

Run specific test file:
```bash
pytest tests/test_customer.py
```

## File Structure