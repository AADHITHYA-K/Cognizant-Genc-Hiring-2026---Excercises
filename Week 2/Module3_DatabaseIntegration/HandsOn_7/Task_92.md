Hands-On: 7
Task: 92

# Alembic Initialization and Configuration Guide

This guide details the setup and configuration of Alembic to manage migrations for the SQLAlchemy ORM models.

## Step 92: Initialization
Run the following command in the terminal to initialize Alembic within the workspace directory:
```bash
alembic init migrations
```
This generates the `alembic.ini` configuration file and a `migrations` directory containing folders for versions, environment scripts, and helper templates.

## Step 93: Configure Database Connection
Open `alembic.ini` and set the `sqlalchemy.url` configuration key to point to your target database.
For our SQLite configuration:
```ini
sqlalchemy.url = sqlite:///college_db_orm.db
```

## Step 94: Configure Migrations Environment
Open `migrations/env.py` and modify it to register your models' metadata for autogeneration.
Import your declarative base (`Base`) from your models file:
```python
from HandsOn_6.Task_75 import Base
target_metadata = Base.metadata
```
This metadata is inspected during autogeneration (`--autogenerate`) to compare the live database schema state against the defined SQLAlchemy Python models.
