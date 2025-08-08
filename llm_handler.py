import json

def create_prompt(schema, natural_language_query):
    """
    Creates a prompt for the language model.
    """
    schema_json = json.dumps(schema, indent=2)

    prompt = f"""
You are a powerful Text-to-SQL model. Your role is to convert natural language queries into SQL queries.
You have been provided with the following database schema:

{schema_json}

Please convert the following natural language query into a SQL query:

"{natural_language_query}"

Return only the SQL query.
"""
    return prompt

def get_sql_from_llm(prompt):
    """
    Simulates calling a language model to get the SQL query.
    In a real application, this would be an API call to a service like Gemini.
    """
    print("\n--- Sending Prompt to LLM ---")
    print(prompt)
    print("--- End of Prompt ---\n")

    # Hardcoded responses for demonstration purposes
    if "how many employees are there" in prompt.lower():
        return "SELECT COUNT(*) FROM employees;"
    elif "who are the employees in the engineering department" in prompt.lower():
        return "SELECT e.name FROM employees e JOIN departments d ON e.department_id = d.id WHERE d.name = 'Engineering';"
    elif "what is the average salary" in prompt.lower():
        return "SELECT AVG(salary) FROM employees;"
    elif "show me all departments" in prompt.lower():
        return "SELECT name FROM departments;"
    else:
        return "SELECT 'Sorry, I could not understand the query.'"

if __name__ == '__main__':
    # This is a mock schema for testing purposes
    mock_schema = {
      "departments": [
        {"name": "id", "type": "INTEGER", "primary_key": 1},
        {"name": "name", "type": "TEXT"}
      ],
      "employees": [
        {"name": "id", "type": "INTEGER", "primary_key": 1},
        {"name": "name", "type": "TEXT"},
        {"name": "department_id", "type": "INTEGER"},
        {"name": "salary", "type": "INTEGER"}
      ]
    }

    test_nl_query = "who are the employees in the engineering department"

    prompt = create_prompt(mock_schema, test_nl_query)
    sql_query = get_sql_from_llm(prompt)

    print(f"Natural Language Query: {test_nl_query}")
    print(f"Generated SQL Query: {sql_query}")
