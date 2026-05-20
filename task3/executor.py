import logging
from database import execute_query
from validator import is_safe_query
from sql_generator import decompose_question, generate_sql, fix_sql_error

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def process_text_to_sql(question: str, schema_info: str) -> dict:
    """Executes the full Text-to-SQL pipeline with a retry mechanism."""
    logging.info(f"Processing Question: {question}")
    
    # 1. Decompose
    logging.info("Step 2: Decomposing question...")
    decomposition = decompose_question(question, schema_info)
    logging.info(f"Decomposition Output: {decomposition}")
    
    # 2. Generate SQL
    logging.info("Step 3: Generating SQL...")
    sql = generate_sql(decomposition, schema_info)
    logging.info(f"Generated SQL: {sql}")
    
    # Pipeline Execution Loop (max 1 retry)
    max_retries = 1
    attempts = 0
    
    while attempts <= max_retries:
        # 3. Validate
        if not is_safe_query(sql):
            logging.error("Validation failed: Query is not a safe SELECT statement.")
            return {
                "question": question,
                "sql": sql,
                "result": [],
                "status": "error",
                "error": "Query validation failed. Only SELECT statements are allowed."
            }
            
        # 4. Execute
        try:
            logging.info(f"Step 4: Executing SQL (Attempt {attempts + 1})...")
            result = execute_query(sql)
            logging.info("Execution successful!")
            
            # Step 6: Return Structured Output
            return {
                "question": question,
                "sql": sql,
                "result": result,
                "status": "success",
            }
            
        except Exception as e:
            error_msg = str(e)
            logging.warning(f"Database Execution Error: {error_msg}")
            
            # 5. Validate and Retry
            if attempts < max_retries:
                logging.info("Step 5: Attempting to fix SQL query...")
                sql = fix_sql_error(sql, error_msg, schema_info)
                logging.info(f"Fixed SQL: {sql}")
                attempts += 1
            else:
                logging.error("Maximum retries reached. Query failed.")
                return {
                    "question": question,
                    "sql": sql,
                    "result": [],
                    "status": "error",
                    "error": error_msg,
                }