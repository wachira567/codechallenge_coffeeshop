import pytest
from customer import Customer
from coffee import Coffee

def test_customer_init_valid():
    c = Customer("Alice")
    assert c.name == "Alice"

def test_customer_init_invalid_name():
    with pytest.raises(ValueError):
        Customer("")
    with pytest.raises(ValueError):
        Customer("A" * 16)

def test_customer_create_order():
    c = Customer("Alice")
    cf = Coffee("Latte")
    c.create_order(cf, 5.0)
    assert len(c.orders()) == 1
    assert cf in c.coffees()

def test_customer_most_aficionado():
    c1 = Customer("Alice")
    c2 = Customer("Bob")
    cf = Coffee("Latte")
    c1.create_order(cf, 5.0)
    c2.create_order(cf, 3.0)
    assert Customer.most_aficionado(cf) == c1