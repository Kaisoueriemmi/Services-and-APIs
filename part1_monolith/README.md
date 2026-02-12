# Part 1: Old Monolithic Version (No SOA)

## Overview

This directory contains the initial monolithic implementation of the inventory management system. It combines the database logic, business logic, and user interface into a single Python script.

## Running the Application

Ensure dependencies are installed and the PostgreSQL database is running.

```bash
# From the Services & APIs/Lab1 directory
pip install -r requirements.txt
python part1_monolith/monolith.py
```

## Question 6: What are the limitations of this monolithic approach?

**Answer:**

**Answer:**

1.  **Hard to maintain:** Everything is in one file. If I want to change the database, I might break the UI code.
2.  **Can't share data:** The database is locked to this specific python script. A mobile app or website can't easily access this data.
3.  **Deployment issues:** Every time I fix a bug, I have to give the new script to everyone.
4.  **Not scalable:** If the app gets popular, I can't just separate the database or the 'server' part because there is no server part. everything runs on the user's computer.
