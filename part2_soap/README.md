# Part 2: SOAP Webservice (SOA)

## Overview

This directory contains the SOAP (Simple Object Access Protocol) implementation of the inventory management system. It exposes the inventory operations (CRUD) via a standardized SOAP interface using the `spyne` library.

## Running the SOAP Service

Ensure dependencies are installed and the PostgreSQL database is running.

```bash
# From the Services & APIs/Lab1 directory
pip install -r requirements.txt
python part2_soap/soap_service.py
```

The WSDL will be available at: `http://localhost:8000/?wsdl`

## Testing (with Postman)

See the `Appendix — Testing SOAP with Postman` section in the main lab instructions or use the Example request below:

**Method:** POST  
**URL:** http://localhost:8000/  
**Headers:** `Content-Type: text/xml`

**Body:**

```xml
<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:spy="spyne.inventory.soap">
   <soapenv:Header/>
   <soapenv:Body>
      <spy:create_product>
         <spy:name>Laptop</spy:name>
         <spy:quantity>10</spy:quantity>
         <spy:price>1200.0</spy:price>
      </spy:create_product>
   </soapenv:Body>
</soapenv:Envelope>
```

## Question 6: How does SOAP enforce structure and contracts compared to the monolithic script?

**Answer:**

**Answer:**

1.  **Strict Rules:** SOAP uses a WSDL file which is like a contract. It tells the client exactly what functions exist and what data types they need (like integer or string).
2.  **No Guessing:** Because of the WSDL, if I try to send "ten" instead of the number 10, the server rejects it automatically. I don't have to write code to check if it's a number.
3.  **Standard:** It's a standard protocol, so it works with any language (Java, C#, Python) as long as they can read XML. The monolith was just Python code.
