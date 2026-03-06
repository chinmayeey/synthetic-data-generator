from faker import Faker
import pandas as pd
import numpy as np

fake = Faker()

def generate_orders(customers_df, n_orders=5000):
    data = {
        "order_id": [f"ORD{1000+i}" for i in range(n_orders)],
        "customer_id": np.random.choice(customers_df['customer_id'], n_orders),
        "amount": np.round(np.random.uniform(10, 500, n_orders), 2),
        "order_date": [fake.date_this_year() for _ in range(n_orders)]
    }
    return pd.DataFrame(data)

if __name__ == "__main__":
    customers = pd.read_csv("../data/customers.csv")
    orders = generate_orders(customers)
    orders.to_csv("../data/orders.csv", index=False)
    print("Orders data generated!")