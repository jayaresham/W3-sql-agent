# agent.py
import time
import logging
from database import execute_query
from validator import is_safe_query
from sql_generator import decompose_question, generate_sql, fix_sql_error, generate_summary

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_sql_agent(question: str, schema_info: str) -> dict:
    start_time = time.time()
    
    # Step 1: Understand Query (Decomposition)
    logging.info("Agent Step 1: Decomposing natural language question...")
    decomp_start = time.time()
    decomposition = decompose_question(question, schema_info)
    logging.info(f"Decomposition completed in {time.time() - decomp_start:.3f}s. Output: {decomposition}")
    
    # Step 2: Generate Initial SQL
    logging.info("Agent Step 2: Generating initial SQL query...")
    gen_start = time.time()
    sql = generate_sql(decomposition, schema_info)
    logging.info(f"Initial SQL generated in {time.time() - gen_start:.3f}s: {sql}")
    
    max_retries = 3
    attempt = 0
    
    while attempt < max_retries:
        attempt_start = time.time()
        logging.info(f"Agent Step 3: Executing SQL (Attempt {attempt + 1}/{max_retries})...")
        
        # Safe Query Validation
        if not is_safe_query(sql):
            logging.error("Agent Security Block: Non-SELECT query or unsafe keyword detected.")
            return {
                "sql": sql,
                "result": [],
                "summary": "Execution blocked: Unsafe query detected. Only SELECT statements are allowed.",
                "status": "error"
            }
            
        try:
            result = execute_query(sql)
            exec_time = time.time() - attempt_start
            logging.info(f"SQL executed successfully in {exec_time:.3f}s.")
            
            # Step 5: Convert result into natural language summary
            logging.info("Agent Step 5: Summarizing database results...")
            summary = generate_summary(question, result, schema_info)
            
            total_duration = time.time() - start_time
            logging.info(f"Agent flow completed successfully in {total_duration:.3f}s.")
            
            return {
                "sql": sql,
                "result": result,
                "summary": summary,
                "status": "success"
            }
            
        except Exception as e:
            error_msg = str(e)
            exec_time = time.time() - attempt_start
            logging.warning(f"Database error on Attempt {attempt + 1}: {error_msg} (Execution time: {exec_time:.3f}s)")
            
            attempt += 1
            if attempt < max_retries:
                logging.info(f"Agent Step 4: Attempting query self-correction (Retry {attempt}/{max_retries - 1})...")
                fix_start = time.time()
                sql = fix_sql_error(sql, error_msg, schema_info)
                logging.info(f"Self-correction completed in {time.time() - fix_start:.3f}s. New SQL: {sql}")
            else:
                logging.error("Agent Error: Maximum retries reached. Self-correction failed.")
                total_duration = time.time() - start_time
                return {
                    "sql": sql,
                    "result": [],
                    "summary": f"Failed to execute query after {max_retries} attempts. Last error: {error_msg}",
                    "status": "error"
                }