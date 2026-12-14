# Code for ETL operations on World's Largest Banks data (SQL Server Edition)
from datetime import datetime
from io import StringIO
import os
from urllib.parse import quote_plus

from bs4 import BeautifulSoup
import pandas as pd
import pyodbc
import requests
from sqlalchemy import create_engine, text


def log_progress(message, log_file='./logs/code_log.txt'):
    """This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing."""
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f'{datetime.now()}: {message}\n')


def ensure_database_exists(server, database, driver='ODBC Driver 17 for SQL Server',
                           trusted_connection='yes', username=None, password=None):
    """Creates the target SQL Server database if it does not already exist."""
    if trusted_connection.lower() == 'yes':
        conn_str = (
            f'DRIVER={{{driver}}};'
            f'SERVER={server};'
            f'DATABASE=master;'
            f'Trusted_Connection=yes;'
            f'TrustServerCertificate=yes;'
        )
    else:
        conn_str = (
            f'DRIVER={{{driver}}};'
            f'SERVER={server};'
            f'DATABASE=master;'
            f'UID={username};'
            f'PWD={password};'
            f'TrustServerCertificate=yes;'
        )

    with pyodbc.connect(conn_str, autocommit=True) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"IF DB_ID(N'{database}') IS NULL CREATE DATABASE [{database}];"
        )


def get_sql_server_engine(server, database, driver='ODBC Driver 17 for SQL Server',
                          trusted_connection='yes', username=None, password=None):
    """Builds and returns a SQLAlchemy Engine connected to Microsoft SQL Server."""
    if trusted_connection.lower() == 'yes':
        odbc_str = (
            f'DRIVER={{{driver}}};'
            f'SERVER={server};'
            f'DATABASE={database};'
            f'Trusted_Connection=yes;'
            f'TrustServerCertificate=yes;'
        )
    else:
        odbc_str = (
            f'DRIVER={{{driver}}};'
            f'SERVER={server};'
            f'DATABASE={database};'
            f'UID={username};'
            f'PWD={password};'
            f'TrustServerCertificate=yes;'
        )

    connection_url = f'mssql+pyodbc:///?odbc_connect={quote_plus(odbc_str)}'
    return create_engine(connection_url)


def extract(url, table_attribs):
    """This function aims to extract the required information from the
    website and save it to a DataFrame. Returns the DataFrame for further processing."""
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find('span', string=table_attribs).find_next('table')
    df = pd.read_html(StringIO(str(table)))[0]

    log_progress('Data extraction complete. Initiating Transformation process')
    return df


def transform(df, csv_path):
    """This function accesses the CSV file for exchange rate information,
    and adds three columns to the DataFrame containing the transformed Market Cap
    values in GBP, EUR, and INR (rounded to 2 decimal places)."""
    exchange_rate = pd.read_csv(csv_path, index_col=0).to_dict()['Rate']

    df['MC_GBP_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['GBP'], 2)
    df['MC_EUR_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['EUR'], 2)
    df['MC_INR_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['INR'], 2)

    log_progress('Data transformation complete. Initiating Loading process')
    return df


def load_to_csv(df, output_path):
    """This function saves the final DataFrame as a CSV file in the provided path."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    log_progress('Data saved to CSV file')


def load_to_db(df, engine, table_name):
    """This function saves the final DataFrame to a Microsoft SQL Server
    database table with the provided name."""
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
    log_progress('Data loaded to SQL Server Database as a table, Executing queries')


def run_query(query_statement, engine):
    """This function runs the T-SQL query on the SQL Server database table
    and returns the resulting rows."""
    with engine.connect() as conn:
        result = conn.execute(text(query_statement)).fetchall()

    log_progress(f'Query executed: {query_statement}')
    return result


if __name__ == '__main__':
    url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
    exchange_rate_csv = './input/exchange_rate.csv'
    output_csv_path = './output/Largest_banks_data.csv'
    table_name = 'Largest_banks'

    # SQL Server configuration (override via environment variables if needed)
    sql_server = os.getenv('SQL_SERVER', 'localhost')
    sql_database = os.getenv('SQL_DATABASE', 'Banks')
    sql_driver = os.getenv('SQL_DRIVER', 'ODBC Driver 17 for SQL Server')
    sql_trusted = os.getenv('SQL_TRUSTED_CONNECTION', 'yes')
    sql_user = os.getenv('SQL_USERNAME')
    sql_password = os.getenv('SQL_PASSWORD')

    # Reset log file for a clean run
    if os.path.exists('./logs/code_log.txt'):
        os.remove('./logs/code_log.txt')

    log_progress('Preliminaries complete. Initiating ETL process')

    # Task 2: Extract
    df = extract(url, 'By market capitalization')

    # Task 3: Transform
    df = transform(df, exchange_rate_csv)
    print("Transformed DataFrame:")
    print(df)

    # Task 4: Load to CSV
    load_to_csv(df, output_csv_path)

    # Task 5: Load to Microsoft SQL Server
    ensure_database_exists(sql_server, sql_database, sql_driver, sql_trusted, sql_user, sql_password)
    engine = get_sql_server_engine(sql_server, sql_database, sql_driver, sql_trusted, sql_user, sql_password)
    load_to_db(df, engine, table_name)

    # Task 6: Run T-SQL queries on SQL Server
    print("\n--- Query 1: All rows ---")
    print(run_query(f'SELECT * FROM {table_name}', engine))

    print("\n--- Query 2: Average Market Cap in GBP Billion ---")
    print(run_query(f'SELECT AVG(MC_GBP_Billion) AS Avg_MC_GBP_Billion FROM {table_name}', engine))

    print("\n--- Query 3: Top 5 Bank Names ---")
    print(run_query(f'SELECT TOP 5 [Bank name] FROM {table_name}', engine))

    log_progress('Process Complete')
    engine.dispose()

    # Task 7: Verify log entries
    print("\n--- Log File Entries ---")
    with open('./logs/code_log.txt', 'r', encoding='utf-8') as f:
        print(f.read())
