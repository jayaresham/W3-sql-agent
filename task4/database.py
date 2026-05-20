import psycopg2
import os
import logging
from dotenv import load_dotenv

load_dotenv()
# Configure your database connection here
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "classicmodels")
DB_USER = os.getenv("DB_USER", "user")
DB_PASS = os.getenv("DB_PASS", "password")
DB_PORT = os.getenv("DB_PORT", "5432")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS, port=DB_PORT
    )

def execute_query(sql: str):
    """Executes a SQL query and returns the results or raises an exception."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql)
        
        # Fetch results and column names
        columns = [desc[0] for desc in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        cursor.close()
        return results
    except Exception as e:
        # Pass the database error back to be handled/fixed by the LLM
        raise e
    finally:
        if conn:
            conn.close()