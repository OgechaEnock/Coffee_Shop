import pytest
from customer import Customer
from coffee import Coffee
from order import Order

class TestOrder:
    def test_order_initialization(self):
        """Test that an order is initialized with customer, coffee, and price"""
        customer = Customer("John")
        coffee = Coffee("Espresso")
        order = Order(customer, coffee, 5.0)
        
        assert order.customer == customer
        assert order.coffee == coffee
        assert order.price == 5.0
    
    def test_order_customer_validation(self):
        """Test that order customer must be a Customer instance"""
        coffee = Coffee("Latte")
        with pytest.raises(TypeError):
            Order("not a customer", coffee, 5.0)
    
    def test_order_coffee_validation(self):
        """Test that order coffee must be a Coffee instance"""
        customer = Customer("Jane")
        with pytest.raises(TypeError):
            Order(customer, "not a coffee", 5.0)
    
    def test_order_price_validation_type(self):
        """Test that order price must be a number"""
        customer = Customer("Mike")
        coffee = Coffee("Mocha")
        with pytest.raises(TypeError):
            Order(customer, coffee, "not a price")
    
    def test_order_price_validation_range_too_low(self):
        """Test that order price must be at least 1.0"""
        customer = Customer("Sarah")
        coffee = Coffee("Americano")
        with pytest.raises(ValueError):
            Order(customer, coffee, 0.5)
    
    def test_order_price_validation_range_too_high(self):
        """Test that order price must be at most 10.0"""
        customer = Customer("Alice")
        coffee = Coffee("Cappuccino")
        with pytest.raises(ValueError):
            Order(customer, coffee, 15.0)
    
    def test_order_price_accepts_int(self):
        """Test that order price accepts integer values"""
        customer = Customer("Bob")
        coffee = Coffee("Macchiato")
        order = Order(customer, coffee, 5)
        assert order.price == 5.0
        assert isinstance(order.price, float)
    
    def test_order_updates_customer_orders(self):
        """Test that creating an order updates customer's orders list"""
        customer = Customer("Charlie")
        coffee = Coffee("Flat White")
        order = Order(customer, coffee, 4.5)
        
        assert order in customer.orders()
    
    def test_order_updates_coffee_orders(self):
        """Test that creating an order updates coffee's orders list"""
        customer = Customer("Diana")
        coffee = Coffee("Cortado")
        order = Order(customer, coffee, 3.5)
        
        assert order in coffee.orders()