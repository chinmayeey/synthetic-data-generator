from faker import Faker
import pandas as pd
import numpy as np

fake = Faker()

def generate_customers(n=1000):
    data = {
        "customer_id": [f"CUST{1000+i}" for i in range(n)],
        "name": [fake.name() for _ in range(n)],
        "email": [fake.email() for _ in range(n)],
        "age": np.random.randint(18, 70, n),
        "country": [fake.country() for _ in range(n)]
    }
    return pd.DataFrame(data)

if __name__ == "__main__":
    customers = generate_customers()
    customers.to_csv("../data/customers.csv", index=False)
    print("Customers data generated!")