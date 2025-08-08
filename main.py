import database
import llm_handler

def main():
    """
    Main function to run the natural language to SQL program.
    """
    # 1. Setup the database
    database.setup_database()

    # 2. Define the natural language query
    nl_query = "who are the employees in the engineering department"
    print(f"Natural Language Query: {nl_query}\n")

    # 3. Get the database schema
    schema = database.get_schema()

    # 4. Create a prompt for the LLM
    prompt = llm_handler.create_prompt(schema, nl_query)

    # 5. Get the SQL query from the LLM
    sql_query = llm_handler.get_sql_from_llm(prompt)
    print(f"Generated SQL Query: {sql_query}\n")

    # 6. Execute the SQL query
    results = database.execute_query(sql_query)
    print(f"Query Results: {results}")

if __name__ == "__main__":
    main()
