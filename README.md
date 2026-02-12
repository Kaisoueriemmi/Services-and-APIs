# Lab 1 - From Monolith to SOAP & REST Webservice

## Simplified Setup

To avoid version conflicts (Python 3.14 issues) and port conflicts (Jenkins on 8000), the services run in Docker on new ports.

### 1. Start All Services (recommended)

Run this single command to start the Database, SOAP Service, and REST API:

```bash
docker-compose up -d --build
```

Access the services:

- **SOAP Service:** http://localhost:8002/?wsdl
- **REST API:** http://localhost:8001/docs
- **Database:** Port 5433

### 2. Run Monolith (Part 1 Only)

The monolithic app has a GUI, so it runs on your computer.
Open a new terminal in `Services & APIs/Lab1` and run:

```bash
python part1_monolith/monolith.py
```

_(Make sure `PyQt5` and `sqlalchemy` are installed: `pip install -r requirements.txt`)_

## Troubleshooting

- If you see "Error connecting to database", ensure Docker containers are running (`docker ps`).
- Services might take a few seconds to start up fully.
