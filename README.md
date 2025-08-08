# Natural Language to SQL Converter

This project is a simple demonstration of how to convert natural language queries into SQL queries using a generative AI model. The program sets up a local SQLite database, fetches its schema, and then uses a simulated language model to convert a natural language query into a SQL query.

## How to Run

1. **Setup the environment:**
   No external libraries are required for this basic version. You just need Python 3 installed.

2. **Run the main script:**
   To run the program, execute the following command in your terminal:
   ```bash
   python main.py
   ```

   The script will:
   - Create a SQLite database file named `company.db`.
   - Set up the schema with `employees` and `departments` tables.
   - Populate the tables with sample data.
   - Convert a hardcoded natural language query to SQL.
   - Execute the SQL query and print the results.

## Project Structure

- `database.py`: Handles all database-related operations, including creating a dummy database, fetching the schema, and executing queries.
- `llm_handler.py`: Responsible for generating the prompt for the language model and simulating the model's response.
- `main.py`: The main entry point of the application, orchestrating the process of converting the natural language query to SQL and executing it.
- `README.md`: This file.
