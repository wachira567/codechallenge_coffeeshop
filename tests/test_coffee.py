import pytest
from coffee import Coffee
from customer import Customer

def test_coffee_init_valid():
    cf = Coffee("Latte")
    assert cf.name == "Latte"

def test_coffee_init_invalid_name():
    with pytest.raises(ValueError):
        Coffee("La")

def test_coffee_orders_customers():
    cf = Coffee("Latte")
    c = Customer("Alice")
    c.create_order(cf, 5.0)
    assert len(cf.orders()) == 1
    assert c in cf.customers()

def test_coffee_num_orders():
    cf = Coffee("Latte")
    c = Customer("Alice")
    c.create_order(cf, 5.0)
    assert cf.num_orders() == 1

def test_coffee_average_price():
    cf = Coffee("Latte")
    c = Customer("Alice")
    c.create_order(cf, 5.0)
    c.create_order(cf, 7.0)
    assert cf.average_price() == 6.0
    cf2 = Coffee("Espresso")
    assert cf2.average_price() == 0.0