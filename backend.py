# backend_fin.py

import psycopg2
from psycopg2 import sql
import os

# --- Database Connection ---
def get_db_connection():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(
            dbname="Roshan",
            user="postgres",
            password="sindhu",
            host="localhost",
            port="5432"
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"Could not connect to the database: {e}")
        return None

# --- CRUD Operations for Assets ---

def create_asset(asset_class_id, ticker_symbol, company_name, current_price):
    """Creates a new asset."""
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO assets (asset_class_id, ticker_symbol, company_name, current_price) VALUES (%s, %s, %s, %s)",
                (asset_class_id, ticker_symbol, company_name, current_price)
            )
            conn.commit()
        conn.close()

def read_assets():
    """Reads all assets."""
    conn = get_db_connection()
    assets = []
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT asset_id, ticker_symbol, company_name, current_price FROM assets")
            assets = cur.fetchall()
        conn.close()
    return assets

def update_asset(asset_id, new_price):
    """Updates an asset's price."""
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE assets SET current_price = %s WHERE asset_id = %s", (new_price, asset_id))
            conn.commit()
        conn.close()

def delete_asset(asset_id):
    """Deletes an asset."""
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM assets WHERE asset_id = %s", (asset_id,))
            conn.commit()
        conn.close()

# --- CRUD Operations for Transactions ---

def create_transaction(account_id, asset_id, trans_type, date, quantity, price):
    """Creates a new transaction."""
    total_amount = quantity * price
    conn = get_db_connection()
    if conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO transactions (account_id, asset_id, transaction_type, transaction_date, quantity, price_per_unit, total_amount) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (account_id, asset_id, trans_type, date, quantity, price, total_amount)
            )
            conn.commit()
        conn.close()

def read_transactions():
    """Reads all transactions."""
    conn = get_db_connection()
    transactions = []
    if conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT t.transaction_id, a.ticker_symbol, t.transaction_type, t.transaction_date, t.quantity, t.price_per_unit, t.total_amount
                FROM transactions t
                JOIN assets a ON t.asset_id = a.asset_id
                ORDER BY t.transaction_date DESC
            """)
            transactions = cur.fetchall()
        conn.close()
    return transactions

# --- Portfolio and Business Insights ---

def get_portfolio_summary():
    """Calculates portfolio summary metrics."""
    conn = get_db_connection()
    summary = {}
    if conn:
        with conn.cursor() as cur:
            # Total Portfolio Value
            cur.execute("""
                SELECT SUM(t.quantity * a.current_price)
                FROM transactions t
                JOIN assets a ON t.asset_id = a.asset_id
                WHERE t.transaction_type = 'buy'
            """)
            total_value = cur.fetchone()[0]
            summary['total_value'] = total_value if total_value else 0

            # Total Invested
            cur.execute("SELECT SUM(total_amount) FROM transactions WHERE transaction_type = 'buy'")
            total_invested = cur.fetchone()[0]
            summary['total_invested'] = total_invested if total_invested else 0

            # Gain/Loss
            summary['total_gain_loss'] = summary['total_value'] - summary['total_invested']

        conn.close()
    return summary

def get_asset_allocation():
    """Gets the portfolio breakdown by asset class."""
    conn = get_db_connection()
    allocation = []
    if conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT ac.class_name, SUM(t.quantity * a.current_price) as value
                FROM transactions t
                JOIN assets a ON t.asset_id = a.asset_id
                JOIN asset_classes ac ON a.asset_class_id = ac.asset_class_id
                WHERE t.transaction_type = 'buy'
                GROUP BY ac.class_name
            """)
            allocation = cur.fetchall()
        conn.close()
    return allocation

def get_business_insights():
    """Provides business insights using aggregate functions."""
    conn = get_db_connection()
    insights = {}
    if conn:
        with conn.cursor() as cur:
            # COUNT of transactions
            cur.execute("SELECT COUNT(*) FROM transactions")
            insights['total_transactions'] = cur.fetchone()[0]

            # SUM of all transaction amounts
            cur.execute("SELECT SUM(total_amount) FROM transactions")
            insights['sum_total_amount'] = cur.fetchone()[0]

            # AVG transaction amount
            cur.execute("SELECT AVG(total_amount) FROM transactions")
            insights['avg_transaction_amount'] = cur.fetchone()[0]

            # MIN transaction amount
            cur.execute("SELECT MIN(total_amount) FROM transactions")
            insights['min_transaction_amount'] = cur.fetchone()[0]

            # MAX transaction amount
            cur.execute("SELECT MAX(total_amount) FROM transactions")
            insights['max_transaction_amount'] = cur.fetchone()[0]
        conn.close()
    return insights

def get_asset_classes():
    """Gets all asset classes."""
    conn = get_db_connection()
    classes = []
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT asset_class_id, class_name FROM asset_classes")
            classes = cur.fetchall()
        conn.close()
    return classes

def get_accounts():
    """Gets all accounts."""
    conn = get_db_connection()
    accounts = []
    if conn:
        with conn.cursor() as cur:
            cur.execute("SELECT account_id, account_name FROM accounts")
            accounts = cur.fetchall()
        conn.close()
    return accounts