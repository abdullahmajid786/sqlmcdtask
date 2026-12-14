## ETL with Python (Microsoft SQL Server Edition)

##### Project for Cloud Data Engineering Roadmap

### Project 01: Acquiring and processing information on the world's largest banks

This project implements a complete **Extract, Transform, and Load (ETL)** pipeline in Python using **Microsoft SQL Server** (via `pyodbc` and `SQLAlchemy`) instead of `sqlite3`.

- **Task 1:** Logging function (`./logs/code_log.txt`)
- **Task 2:** Extraction of data from Wikipedia (`List of largest banks`)
- **Task 3:** Transformation of Market Cap into GBP, EUR, and INR using `./input/exchange_rate.csv`
- **Task 4:** Loading transformed data to CSV (`./output/Largest_banks_data.csv`)
- **Task 5:** Loading transformed data to **Microsoft SQL Server** (`Banks` database, `Largest_banks` table)
- **Task 6:** Running T-SQL verification queries on SQL Server (`SELECT *`, `AVG(MC_GBP_Billion)`, `SELECT TOP 5 [Bank name]`)
- **Task 7:** Verifying log entries

## Prerequisites

1. Microsoft SQL Server running locally (default: `localhost`) or remotely.
2. [ODBC Driver 17 (or 18) for SQL Server](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server).
3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

By default, the script connects to `localhost` using Windows Authentication (`Trusted_Connection=yes`) and creates/uses the `Banks` database. You can override settings with environment variables:

- `SQL_SERVER` (default: `localhost`)
- `SQL_DATABASE` (default: `Banks`)
- `SQL_DRIVER` (default: `ODBC Driver 17 for SQL Server`)
- `SQL_TRUSTED_CONNECTION` (default: `yes`)
- `SQL_USERNAME` / `SQL_PASSWORD` (used when `SQL_TRUSTED_CONNECTION=no`)

## How to Run

```bash
python banks_project.py
```

Or open and run [banks_project.ipynb](./banks_project.ipynb).

## Architecture

![architecture](./archiecture.jpeg)
