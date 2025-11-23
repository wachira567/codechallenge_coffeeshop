from customer import Customer
from coffee import Coffee

# Create customers
c1 = Customer("Alice")
c2 = Customer("Bob")

# Create coffees
cf1 = Coffee("Latte")
cf2 = Coffee("Espresso")

# Create orders
o1 = c1.create_order(cf1, 5.0)
o2 = c1.create_order(cf2, 3.0)
o3 = c2.create_order(cf1, 4.0)

# Test methods
print("Alice's orders:", len(c1.orders()))
print("Alice's coffees:", [c.name for c in c1.coffees()])
print("Latte's customers:", [c.name for c in cf1.customers()])
print("Latte's num_orders:", cf1.num_orders())
print("Latte's average_price:", cf1.average_price())
print("Most aficionado of Latte:", Customer.most_aficionado(cf1).name if Customer.most_aficionado(cf1) else None)