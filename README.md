# DummyJSON ETL Pipeline

A Python-based ETL pipeline that extracts Products, Users, and Carts data from the DummyJSON REST API, transforms it using Pandas, and loads it into a PostgreSQL database.

## Project Overview

This project demonstrates the basic ETL (Extract, Transform, Load) process using Python and PostgreSQL.

### ETL Workflow

1. **Extract:** Fetch Products, Users, and Carts data from the DummyJSON REST API using Python Requests.
2. **Transform:** Process and transform the extracted data using Pandas DataFrames.
3. **Load:** Store the transformed datasets into PostgreSQL tables using SQLAlchemy.

## Tech Stack

- Python
- Pandas
- Requests
- REST API
- PostgreSQL
- SQLAlchemy
- Git & GitHub

## Project Structure

```text
dummyjson-etl-pipeline/
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   └── analysis.sql
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Database Tables

- Products
- Users
- Carts

## SQL Analysis

SQL queries are included in `sql/analysis.sql` for:
- Product analysis
- Average product price
- Low-stock products
- User distribution by city
- Cart analysis

## Setup and Execution

1. Clone the repository:

```bash
git clone https://github.com/kunalkute143/dummyjson-etl-pipeline.git
cd dummyjson-etl-pipeline
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file using `.env.example` and configure your PostgreSQL credentials.

4. Create a PostgreSQL database named `dummyjson`.

5. Run the pipeline:

```bash
python main.py
```

## Author

Kunal Kute
