import os
import json
from google import genai
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
# Initialize the Gemini Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# Define Structured Output for Decomposition (Step 2)
class QueryDecomposition(BaseModel):
    intent: str
    tables: list[str]
    columns: list[str]
    filters: str = Field(description="SQL filters, e.g., country = 'Germany', or 'None'")
    joins: str = Field(description="SQL join conditions, or 'None'")

def decompose_question(question: str, schema_info: str) -> str:
    """Step 2: Breaks down the natural language question into structured components."""
    prompt = f"""
    You are an expert SQL assistant. Decompose the following question based on the database schema provided.
    
    Database Schema:
    {schema_info}
    
    Question: {question}
    """
    
    response = client.models.generate_content(
        model='gemini-3.1-flash-lite',
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": QueryDecomposition
        }
    )
    return response.text # Returns JSON string matching the Pydantic schema

def generate_sql(decomposition_json: str, schema_info: str) -> str:
    """Step 3: Generates the actual SQL query from the decomposed structure."""
    prompt = f"""
    You are a PostgreSQL expert. Write a pure, valid SQL SELECT query based on the following structured requirements and schema.
    
    CRITICAL POSTGRESQL RULE:
    If column or table names are camelCase (e.g., customerNumber, orderDate), you MUST wrap them in double quotes in the SQL query.
    Example: SELECT o."orderNumber", c."customerName" FROM orders o JOIN customers c ON o."customerNumber" = c."customerNumber"
    
    Output ONLY the pure SQL code. No markdown formatting, no backticks, no explanations.

    Database Schema:
    {schema_info}
    
    Structured Requirements:
    {decomposition_json}
    """
    
    response = client.models.generate_content(
        model='gemini-3.1-flash-lite',
        contents=prompt
    )
    return response.text.replace("```sql", "").replace("```", "").strip()

def fix_sql_error(bad_sql: str, error_msg: str, schema_info: str) -> str:
    """Step 5: Attempts to fix a SQL query that failed to execute."""
    prompt = f"""
    You are a PostgreSQL expert. The following SQL query failed with an error. 
    Fix the query and return ONLY the corrected SQL code. No markdown, no explanations.
    
    Database Schema:
    {schema_info}
    
    Bad SQL:
    {bad_sql}
    
    Error Message:
    {error_msg}
    """
    
    response = client.models.generate_content(
        model='gemini-3.1-flash-lite',
        contents=prompt
    )
    return response.text.replace("```sql", "").replace("```", "").strip()

def generate_summary(question: str, result: list, schema_info: str) -> str:
    """Generates a clean natural language summary from database results."""
    prompt = f"""
    You are a database assistant. Based on the user's question, the database schema, and the query execution results, provide a clear, natural language answer. 
    Do not output markdown tables, raw JSON, or raw numbers alone. Explain the output in a simple, professional sentence.

    Database Schema:
    {schema_info}
    
    User Question: {question}
    Query Result: {result}
    """
    try:
        response = client.models.generate_content(
            model='gemini-3.1-flash-lite',
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Retrieved {len(result)} records, but could not generate a text summary due to an error."