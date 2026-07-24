# Hands-On: 7
# Task: 95

import os
import sys
import subprocess
import sqlite3

def run_command(command, cwd):
    print(f"Running command: {command} inside {cwd}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd=cwd)
    print("STDOUT:")
    print(result.stdout)
    if result.stderr:
        print("STDERR:")
        print(result.stderr)
    return result.returncode == 0

def configure_alembic():
    base_dir = r"c:\Users\LENOVO\Desktop\Week 2\Module3_DatabaseIntegration"
    
    # 92. Run alembic init migrations if not initialized
    if not os.path.exists(os.path.join(base_dir, "alembic.ini")):
        run_command("alembic init migrations", base_dir)

    # 93. Edit alembic.ini to set connection string
    ini_path = os.path.join(base_dir, "alembic.ini")
    with open(ini_path, "r") as f:
        content = f.read()

    target_url = "sqlalchemy.url = sqlite:///college_db_migration.db"
    if "sqlalchemy.url = driver://user:pass@localhost/dbname" in content:
        content = content.replace("sqlalchemy.url = driver://user:pass@localhost/dbname", target_url)
    elif "sqlalchemy.url =" in content:
        # Replace existing url definition
        lines = content.splitlines()
        for idx, line in enumerate(lines):
            if line.startswith("sqlalchemy.url"):
                lines[idx] = target_url
                break
        content = "\n".join(lines)
    else:
        content += f"\n{target_url}\n"

    with open(ini_path, "w") as f:
        f.write(content)

    # 94. Edit migrations/env.py to register models metadata
    env_py_path = os.path.join(base_dir, "migrations", "env.py")
    if os.path.exists(env_py_path):
        with open(env_py_path, "r") as f:
            env_content = f.read()

        # We add model imports and target_metadata reference
        if "from HandsOn_6.Task_75 import Base" not in env_content:
            import_lines = (
                "\nimport sys\nimport os\n"
                "sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))\n"
                "from Module3_DatabaseIntegration.HandsOn_6.Task_75 import Base\n"
            )
            # Add after "from alembic import context"
            if "from alembic import context" in env_content:
                env_content = env_content.replace(
                    "from alembic import context",
                    "from alembic import context" + import_lines
                )
            else:
                env_content = import_lines + env_content

        if "target_metadata = None" in env_content:
            env_content = env_content.replace("target_metadata = None", "target_metadata = Base.metadata")

        with open(env_py_path, "w") as f:
            f.write(env_content)

    # Remove existing SQLite file if it exists to allow full initial upgrade from scratch
    # This must be done BEFORE autogenerate so Alembic emits table creation DDL
    db_path = os.path.join(base_dir, "college_db_migration.db")
    if os.path.exists(db_path):
        try:
            os.remove(db_path)
        except Exception:
            pass

    # 95. Run alembic revision --autogenerate -m "initial schema"
    # To run this successfully, we remove any existing versions to start fresh
    versions_dir = os.path.join(base_dir, "migrations", "versions")
    if os.path.exists(versions_dir):
        for f in os.listdir(versions_dir):
            if f.endswith(".py"):
                os.remove(os.path.join(versions_dir, f))
                
    run_command('alembic revision --autogenerate -m "initial schema"', base_dir)

    # 97. Run alembic upgrade head to apply migrations
    run_command("alembic upgrade head", base_dir)

    # Verify that alembic_version table and schema are created
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        print("Created tables in database:", tables)
        conn.close()

if __name__ == "__main__":
    configure_alembic()
