# Module 3: Database Integration — Student Course Registration System

This repository contains the complete solutions for all 7 Hands-On exercises (108 steps total) of the Digital Nurture 5.0 Database Integration module. 

## Folder Structure

```
Module3_DatabaseIntegration/
├── .gitignore
├── README.md
├── HandsOn_1/
│   ├── Task_01.sql
│   ├── Task_02.sql
│   └── Task_03.sql
├── HandsOn_2/
│   ├── Task_15.sql
│   ├── Task_16.sql
│   ├── Task_17.sql
│   ├── Task_18.sql
│   ├── Task_20.sql
│   ├── Task_25.sql
│   └── Task_30.sql
├── HandsOn_3/
│   ├── Task_35.sql
│   ├── Task_39.sql
│   └── Task_44.sql
├── HandsOn_4/
│   ├── Task_48.sql
│   └── Task_56.py
├── HandsOn_5/
│   ├── Task_60.js
│   ├── Task_65.js
│   └── Task_71.js
├── HandsOn_6/
│   ├── Task_75.py
│   ├── Task_80.py
│   └── Task_87.py
└── HandsOn_7/
    ├── Task_92.md
    ├── Task_95.py
    └── Task_102.py
```

## Setup & Running Instructions

### Prerequisite installations:
- Python 3.10+
- PostgreSQL Server / MySQL Server 8.x
- MongoDB Community Server & mongosh (or MongoDB Compass)
- Python packages: `pip install sqlalchemy alembic pymongo psycopg2-binary mysql-connector-python`

### 1. SQL Exercises (Hands-On 1 to 4)
- **Hands-On 1 (DDL & Schema Design):** Execute [Task_01.sql](HandsOn_1/Task_01.sql) to set up tables. Review normalisation analysis in [Task_02.sql](HandsOn_1/Task_02.sql) and schema evolution queries in [Task_03.sql](HandsOn_1/Task_03.sql).
- **Hands-On 2 (CRUD, Joins, Aggregations):** Execute tasks in sequence starting from [Task_15.sql](HandsOn_2/Task_15.sql) to populate and query database records.
- **Hands-On 3 (Subqueries, Views, Stored Procedures):** Run advanced views and stored procedures using [Task_35.sql](HandsOn_3/Task_35.sql), [Task_39.sql](HandsOn_3/Task_39.sql), and [Task_44.sql](HandsOn_3/Task_44.sql).
- **Hands-On 4 (Query Plans & Optimization):** Review [Task_48.sql](HandsOn_4/Task_48.sql) for EXPLAIN index scan analysis.

### 2. Python & ORM Exercises
- **N+1 Problem Simulation:** Run `python HandsOn_4/Task_56.py` to compare database round-trip times between sequential selects and SQL join query fetches.
- **SQLAlchemy ORM Integration (Hands-On 6):** Run model initialization via `python HandsOn_6/Task_75.py`. Run session database CRUD queries via `python HandsOn_6/Task_80.py`. Verify `joinedload` query performance using `python HandsOn_6/Task_87.py`.
- **Database Migrations using Alembic (Hands-On 7):** Run `python HandsOn_7/Task_95.py` to generate baseline migration revisions. Run `python HandsOn_7/Task_102.py` to simulate incremental schema changes, apply heads, downgrade base, and execute rollbacks.

### 3. MongoDB JS Scripts (Hands-On 5)
- Run `mongosh HandsOn_5/Task_60.js` to insert feedback collections.
- Run `mongosh HandsOn_5/Task_65.js` to execute reads, updates, and deletes.
- Run `mongosh HandsOn_5/Task_71.js` to execute unwinding aggregation pipelines and verify indexing execution stats.
