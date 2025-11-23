import pytest
from order import Order
from customer import Customer
from coffee import Coffee

def test_order_init_valid():
    c = Customer("Alice")
    cf = Coffee("Latte")
    o = Order(c, cf, 5.0)
    assert o.customer == c
    assert o.coffee == cf
    assert o.price == 5.0

def test_order_init_invalid_price():
    c = Customer("Alice")
    cf = Coffee("Latte")
    with pytest.raises(ValueError):
        Order(c, cf, 0.5)
    with pytest.raises(ValueError):
        Order(c, cf, 11.0)

def test_order_price_setter():
    c = Customer("Alice")
    cf = Coffee("Latte")
    o = Order(c, cf, 5.0)
    o.price = 6.0
    assert o.price == 6.0
    with pytest.raises(ValueError):
        o.price = 0.5