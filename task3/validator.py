import re

def is_safe_query(sql: str) -> bool:
    """Validates that the query is a SELECT statement and prevents mutations."""
    # Remove leading/trailing whitespaces and comments
    clean_sql = re.sub(r'--.*$', '', sql, flags=re.MULTILINE).strip().upper()
    
    if not clean_sql.startswith("SELECT"):
        return False
        
    # Block list of dangerous keywords anywhere in the query
    dangerous_keywords = ["INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "TRUNCATE", "GRANT", "REVOKE"]
    
    # Check for isolated dangerous keywords
    for keyword in dangerous_keywords:
        if re.search(rf'\b{keyword}\b', clean_sql):
            return False
            
    return True