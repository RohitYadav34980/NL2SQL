import sqlite3

def get_db_connection(db_file="company.db"):
    """
    Create a database connection to a SQLite database.
    """
    conn = sqlite3.connect(db_file)
    return conn

def setup_database():
    """
    Create and populate the database with some sample data.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Drop tables if they exist
    cursor.execute("DROP TABLE IF EXISTS employees")
    cursor.execute("DROP TABLE IF EXISTS departments")

    # Create departments table
    cursor.execute("""
    CREATE TABLE departments (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
    """)

    # Create employees table
    cursor.execute("""
    CREATE TABLE employees (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        department_id INTEGER,
        salary INTEGER,
        FOREIGN KEY (department_id) REFERENCES departments (id)
    )
    """)

    # Insert sample data
    cursor.execute("INSERT INTO departments (id, name) VALUES (1, 'Engineering'), (2, 'HR')")
    cursor.execute("INSERT INTO employees (id, name, department_id, salary) VALUES (1, 'Alice', 1, 90000)")
    cursor.execute("INSERT INTO employees (id, name, department_id, salary) VALUES (2, 'Bob', 1, 80000)")
    cursor.execute("INSERT INTO employees (id, name, department_id, salary) VALUES (3, 'Charlie', 2, 60000)")

    conn.commit()
    conn.close()
    print("Database setup complete.")

def get_schema():
    """
    Fetches the database schema.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    schema = {}

    # Get list of tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    for table_name_tuple in tables:
        table_name = table_name_tuple[0]
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()

        column_details = []
        for col in columns:
            column_details.append({
                "name": col[1],
                "type": col[2],
                "notnull": col[3],
                "default_value": col[4],
                "primary_key": col[5]
            })
        schema[table_name] = column_details

    conn.close()
    return schema

def execute_query(query):
    """
    Executes a SQL query and returns the results.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return results
    except sqlite3.Error as e:
        conn.close()
        return f"An error occurred: {e}"

if __name__ == '__main__':
    setup_database()
    schema = get_schema()
    import json
    print("\nDatabase Schema:")
    print(json.dumps(schema, indent=2))

    print("\nTesting query execution:")
    test_query = "SELECT name FROM employees WHERE salary > 70000"
    results = execute_query(test_query)
    print(f"Results for '{test_query}': {results}")
