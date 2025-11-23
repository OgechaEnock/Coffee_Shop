import pytest
from customer import Customer
from coffee import Coffee
from order import Order

class TestCustomer:
    def test_customer_initialization(self):
        """Test that a customer is initialized with a name"""
        customer = Customer("John")
        assert customer.name == "John"
    
    def test_customer_name_validation_string(self):
        """Test that customer name must be a string"""
        with pytest.raises(TypeError):
            Customer(123)
    
    def test_customer_name_validation_length_too_short(self):
        """Test that customer name must be at least 1 character"""
        with pytest.raises(ValueError):
            Customer("")
    
    def test_customer_name_validation_length_too_long(self):
        """Test that customer name must be at most 15 characters"""
        with pytest.raises(ValueError):
            Customer("ThisNameIsTooLong")
    
    def test_customer_orders(self):
        """Test that customer.orders() returns list of orders"""
        customer = Customer("Jane")
        coffee = Coffee("Mocha")
        order1 = customer.create_order(coffee, 5.0)
        order2 = customer.create_order(coffee, 6.0)
        
        assert len(customer.orders()) == 2
        assert order1 in customer.orders()
        assert order2 in customer.orders()
    
    def test_customer_coffees(self):
        """Test that customer.coffees() returns unique list of coffees"""
        customer = Customer("Mike")
        coffee1 = Coffee("Americano")
        coffee2 = Coffee("Latte")
        
        customer.create_order(coffee1, 4.0)
        customer.create_order(coffee2, 5.0)
        customer.create_order(coffee1, 4.5)
        
        coffees = customer.coffees()
        assert len(coffees) == 2
        assert coffee1 in coffees
        assert coffee2 in coffees
    
    def test_customer_create_order(self):
        """Test that customer.create_order() creates a new order"""
        customer = Customer("Sarah")
        coffee = Coffee("Espresso")
        order = customer.create_order(coffee, 3.5)
        
        assert isinstance(order, Order)
        assert order.customer == customer
        assert order.coffee == coffee
        assert order.price == 3.5
    
    def test_most_aficionado_with_orders(self):
        """Test Customer.most_aficionado() returns customer who spent most"""
        customer1 = Customer("Alice")
        customer2 = Customer("Bob")
        coffee = Coffee("Cappuccino")
        
        customer1.create_order(coffee, 5.0)
        customer1.create_order(coffee, 6.0)
        customer2.create_order(coffee, 4.0)
        
        assert Customer.most_aficionado(coffee) == customer1
    
    def test_most_aficionado_no_orders(self):
        """Test Customer.most_aficionado() returns None when no orders"""
        coffee = Coffee("Macchiato")
        assert Customer.most_aficionado(coffee) is None