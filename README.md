# Synthetic Data Generator for Analytics

## 📌 Project Overview

This project generates **realistic synthetic datasets** that can be used for **data analytics, dashboard development, and machine learning experimentation** without exposing sensitive production data.

The system automatically creates multiple related datasets such as **customers and orders**, ensuring relational consistency so analysts can simulate real-world business scenarios.

This project demonstrates **data generation, automation, Python programming, and data engineering concepts**.

---

## 🚀 Features

* Generate **realistic customer data**
* Generate **order transactions linked to customers**
* Control dataset size for testing large-scale analytics
* Export generated datasets to **CSV files**
* Ready to use for **Power BI, Tableau, SQL analysis, or ML models**

---

## 🛠 Tech Stack

* **Python**
* **Pandas**
* **NumPy**
* **Faker**
* **Matplotlib** (optional for visualization)
* **Jupyter Notebook** (for experimentation)

---

## 📂 Project Structure

```
synthetic-data-generator
│
├── data/
│   ├── customers.csv
│   └── orders.csv
│
├── scripts/
│   ├── generate_customers.py
│   ├── generate_orders.py
│   └── main.py
│
├── notebooks/
│   └── demo.ipynb
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/chinmayeey/synthetic-data-generator.git
cd synthetic-data-generator
```

Create a virtual environment:

```
python -m venv venv
```

Activate the environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

Run the main script:

```
python scripts/main.py
```

After execution, the generated datasets will appear in the **data folder**:

* `customers.csv`
* `orders.csv`

---

## 📊 Example Generated Data

### Customers Dataset

| customer_id | name        | email                                     | age | country |
| ----------- | ----------- | ----------------------------------------- | --- | ------- |
| CUST1000    | John Smith  | [john@email.com](mailto:john@email.com)   | 34  | USA     |
| CUST1001    | Maria Lopez | [maria@email.com](mailto:maria@email.com) | 29  | Spain   |

### Orders Dataset

| order_id | customer_id | amount | order_date |
| -------- | ----------- | ------ | ---------- |
| ORD1000  | CUST1001    | 120.50 | 2025-02-12 |
| ORD1001  | CUST1003    | 54.20  | 2025-02-15 |

---

## 📈 Possible Use Cases

* Dashboard development
* Testing ETL pipelines
* Machine learning model experimentation
* SQL query practice
* Data engineering testing environments

---

## 🔍 Future Improvements

* Add **product and payment datasets**
* Export data to **SQL databases**
* Build a **Power BI / Tableau dashboard using the generated data**
* Add **data distribution controls**

---

## 👩‍💻 Author

**Chinmayee Y**

Aspiring **Data Analyst / Data Scientist** skilled in:

* Python
* SQL
* Power BI
* Data Visualization
* Analytics

---

## ⭐ If you like this project

Consider giving the repository a **star** on GitHub!
