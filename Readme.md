# Sales ETL Pipeline

A modular ETL (Extract, Transform, Load) pipeline built with Python, Pandas, and PostgreSQL. The project reads sales data from an Excel file, cleans and transforms it, loads the processed data into a PostgreSQL database, and generates an ETL execution report.

## Features

- Extracts sales data from Excel
- Cleans and transforms data using Pandas
- Removes duplicate records
- Handles missing values
- Standardizes text fields
- Converts and validates dates
- Loads cleaned data into PostgreSQL
- Uses parameterized SQL queries
- Supports transaction rollback on failure
- Generates an ETL execution report

## Project Structure

```
sales-etl-pipeline/
│
├── data/
│   └── dirty_sales.xlsx
│
├──DB
│   └──schema.sql
├── src/
│   ├── main.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── db.py
│   └── report.py
│
├── schema.sql
├── requirements.txt
└── README.md
```

## Tech Stack

- Python 3
- Pandas
- PostgreSQL
- Psycopg
- python-dotenv
- Dataclasses

## ETL Workflow

```
Excel File
    │
    ▼
Extract
    │
    ▼
Transform
    │
    ▼
Load to PostgreSQL
    │
    ▼
ETL Report
```

## Database Schema

Run the SQL script before executing the project:

```bash
psql -U postgres -d <database_name> -f schema.sql
```

## Installation

```bash
git clone https://github.com/<your-username>/sales-etl-pipeline.git

cd sales-etl-pipeline

pip install -r requirements.txt
```

## Configure Environment Variables

Create a `.env` file in the project root.

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=postgres
DB_PASSWORD=your_password
```

## Run

```bash
python src/main.py
```

## Sample ETL Report

```
========== ETL REPORT ==========
Records Read            : 500
Duplicates Removed      : 18
Missing Values          : {...}
Invalid Dates           : 4
Records After Cleaning  : 478
Records Inserted        : 478
Status                  : SUCCESS
Error                   :s
================================
```

## Future Improvements

- Logging
- Batch inserts
- Unit tests
- Docker support
- Airflow orchestration
- Automated scheduling