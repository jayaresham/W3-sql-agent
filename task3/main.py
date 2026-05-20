import json
from executor import process_text_to_sql

# IMPORTANT: Replace this with your actual database schema descriptions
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

def main():
    # Example question from your assignment
    test_question = "Show all orders placed by customers in Germany"
    
    print("--- Starting Text-to-SQL Pipeline ---")
    output = process_text_to_sql(test_question, SCHEMA_CONTEXT)
    
    print("\n--- Final Structured Output ---")
    # Print the resulting JSON beautifully formatted
    print(json.dumps(output, indent=4, default=str))

if __name__ == "__main__":
    main()