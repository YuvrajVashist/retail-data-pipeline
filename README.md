# Retail Sales Data Pipeline

A beginner-friendly end-to-end data engineering project using Python, Pandas, SQLite and SQL.

## Architecture

CSV source -> Python/Pandas ETL -> SQLite database -> SQL analytics

## Project features
- Extract data from a CSV file
- Remove duplicate order IDs
- Handle missing and invalid values
- Validate quantity and unit price
- Calculate sales amount
- Load cleaned data into SQLite
- Analyze revenue, products, customers and monthly sales using SQL

## Dataset
The included synthetic dataset contains sales orders with order date, customer, product, category, quantity and unit price. It also includes a few duplicate and incomplete rows to demonstrate data cleaning.

## Run the project

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/retail-data-pipeline.git
   cd retail-data-pipeline
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   ```
   Windows:
   ```bash
   .venv\Scripts\activate
   ```
   macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the pipeline:
   ```bash
   python src/pipeline.py
   ```

The script creates `retail.db` in the project root with a cleaned `orders` table.

## Analytics
Run the SQL statements in `sql/analytics.sql` using SQLite, for example with DB Browser for SQLite or the sqlite3 command-line tool.

## Data quality rules
- Order ID must be present and unique
- Order date must parse correctly
- Customer ID and product fields must be present
- Quantity must be positive
- Unit price must be zero or greater

## Future improvements
- Replace SQLite with PostgreSQL
- Schedule pipeline runs using Apache Airflow
- Add automated tests and logging
- Store data in Parquet
- Create a dashboard
- Add incremental loading

## Concepts demonstrated
ETL, data cleaning, validation, relational database loading, SQL aggregation, data quality and version control.
