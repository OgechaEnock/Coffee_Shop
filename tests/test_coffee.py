import pytest
from customer import Customer
from coffee import Coffee
from order import Order

class TestCoffee:
    def test_coffee_initialization(self):
        """Test that a coffee is initialized with a name"""
        coffee = Coffee("Espresso")
        assert coffee.name == "Espresso"
    
    def test_coffee_name_validation_string(self):
        """Test that coffee name must be a string"""
        with pytest.raises(TypeError):
            Coffee(123)
    
    def test_coffee_name_validation_length(self):
        """Test that coffee name must be at least 3 characters"""
        with pytest.raises(ValueError):
            Coffee("Ab")
    
    def test_coffee_orders(self):
        """Test that coffee.orders() returns list of orders"""
        coffee = Coffee("Latte")
        customer1 = Customer("John")
        customer2 = Customer("Jane")
        
        order1 = Order(customer1, coffee, 5.0)
        order2 = Order(customer2, coffee, 6.0)
        
        assert len(coffee.orders()) == 2
        assert order1 in coffee.orders()
        assert order2 in coffee.orders()
    
    def test_coffee_customers(self):
        """Test that coffee.customers() returns unique list of customers"""
        coffee = Coffee("Mocha")
        customer1 = Customer("Alice")
        customer2 = Customer("Bob")
        
        Order(customer1, coffee, 4.0)
        Order(customer2, coffee, 5.0)
        Order(customer1, coffee, 4.5)
        
        customers = coffee.customers()
        assert len(customers) == 2
        assert customer1 in customers
        assert customer2 in customers
    
    def test_coffee_num_orders(self):
        """Test that coffee.num_orders() returns correct count"""
        coffee = Coffee("Americano")
        customer = Customer("Mike")
        
        assert coffee.num_orders() == 0
        
        Order(customer, coffee, 3.0)
        assert coffee.num_orders() == 1
        
        Order(customer, coffee, 3.5)
        assert coffee.num_orders() == 2
    
    def test_coffee_average_price(self):
        """Test that coffee.average_price() calculates correctly"""
        coffee = Coffee("Cappuccino")
        customer = Customer("Sarah")
        
        assert coffee.average_price() == 0
        
        Order(customer, coffee, 4.0)
        Order(customer, coffee, 6.0)
        Order(customer, coffee, 5.0)
        
        assert coffee.average_price() == 5.0