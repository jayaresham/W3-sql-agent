# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import run_sql_agent

app = FastAPI(title="Agentic Text-to-SQL API")

SCHEMA_CONTEXT = """
Database Schema (PostgreSQL):

1. productlines (productLine, textDescription, htmlDescription, image)
   - Primary Key: productLine

2. products (productCode, productName, productLine, productScale, productVendor, productDescription, quantityInStock, buyPrice, MSRP)
   - Primary Key: productCode
   - Foreign Key: productLine references productlines(productLine)

3. orderdetails (orderNumber, productCode, quantityOrdered, priceEach, orderLineNumber)
   - Composite Primary Key: (orderNumber, productCode)
   - Foreign Key: orderNumber references orders(orderNumber)
   - Foreign Key: productCode references products(productCode)

4. orders (orderNumber, orderDate, requiredDate, shippedDate, status, comments, customerNumber)
   - Primary Key: orderNumber
   - Foreign Key: customerNumber references customers(customerNumber)

5. customers (customerNumber, customerName, contactLastName, contactFirstName, phone, addressLine1, addressLine2, city, state, postalCode, country, salesRepEmployeeNumber, creditLimit)
   - Primary Key: customerNumber
   - Foreign Key: salesRepEmployeeNumber references employees(employeeNumber)

6. payments (customerNumber, checkNumber, paymentDate, amount)
   - Composite Primary Key: (customerNumber, checkNumber)
   - Foreign Key: customerNumber references customers(customerNumber)

7. employees (employeeNumber, lastName, firstName, extension, email, officeCode, reportsTo, jobTitle)
   - Primary Key: employeeNumber
   - Foreign Key: officeCode references offices(officeCode)
   - Foreign Key: reportsTo references employees(employeeNumber)

8. offices (officeCode, city, phone, addressLine1, addressLine2, state, country, postalCode, territory)
   - Primary Key: officeCode
"""

class QueryRequest(BaseModel):
    question: str

@app.post("/agent/sql")
def handle_agent_query(request: QueryRequest):
    """Processes natural language requests, executes secure SQL, and returns structured data."""
    try:
        response = run_sql_agent(request.question, SCHEMA_CONTEXT)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal agent system error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    # Runs the local development API server
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)