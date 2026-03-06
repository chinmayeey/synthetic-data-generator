import pandas as pd
from generate_customers import generate_customers
from generate_orders import generate_orders

customers = generate_customers()
customers.to_csv("data/customers.csv", index=False)

orders = generate_orders(customers)
orders.to_csv("data/orders.csv", index=False)

print("All synthetic data generated successfully!")
