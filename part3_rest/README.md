# Part 3: RESTful Webservice (SOA)

## Overview

This directory contains the RESTful API implementation using FastAPI. It exposes the inventory operations via standard HTTP methods (GET, POST, PUT, DELETE) and JSON data.

## Running with Docker Compose

Part 3 is designed to run in a containerized environment alongside the database.

1.  Navigate to the `Services & APIs/Lab1` directory.
2.  Run:

    ```bash
    docker-compose up --build
    ```

    This will start both the PostgreSQL database and the FastAPI application.

3.  **Run Tests:**
    To run the unit tests inside the container:
    ```bash
    docker-compose exec rest_api pytest
    ```

The API will be accessible at: `http://localhost:8000`
Automatic Documentation (Swagger UI): `http://localhost:8000/docs`

## Question 6: Compare SOAP vs REST (readability, usability, integration)

**Answer:**

1.  **Readability:** REST is easier to read because it uses simple JSON. SOAP uses XML which is very cluttered.
2.  **Ease of use:** I can test REST in my browser. For SOAP ensuring the XML is perfect is hard.
3.  **Integration:** modern apps use REST. SOAP is only for old enterprise systems.
