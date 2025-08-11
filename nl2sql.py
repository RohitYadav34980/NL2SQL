import os
import json
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from sqlalchemy import create_engine
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_core.output_parsers import JsonOutputParser

# Load environment variables from .env file
load_dotenv()
DB_URI = os.getenv("DB_URI")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature = 0.0
)
print(f"db uri: {DB_URI}")
engine = create_engine(DB_URI)

db = SQLDatabase(engine)

def generate_sql_query(natural_language_query,db):
    prompt = f"""
    You are a senior data engineer. Convert the user's natural-language request into EXACTLY ONE valid SQL statement that can be executed directly against the database described below.

    CRITICAL RULES:
    - **Do not write any updation query**.
    - For complex queries you use CTE or nested queries.
    - Output ONLY the SQL statement. No explanations. No code fences.
    - Use only tables/columns present in the provided schema.
    - Prefer explicit JOINs; qualify schema names if present.
    - If the query lacks a limit, append LIMIT 10.
    - Use idiomatic date/time functions; "last X days" is relative to current_timestamp.
    - Include GROUP BY when aggregating; provide clear column aliases.
    - Do not invent columns/tables.
    
    OUTPUT RULES:
    - Must provide json output in the following format:
        {{ sql : [```sql
        sql query
        ```,]}}
    - No explanations to be provided.
    - return a list of sql queries.
       
    user query: 
    {natural_language_query}
    
    database schema: 
    {db.table_info}
    """
    response = llm.invoke(
        prompt,
    )
    # print(response)
    return response.content

query = """
1.  **Customer Spending & Film Preferences:**
    "Identify the top 10 customers who have spent the most money on films categorized as either 'Action' or 'Comedy'. For each of these customers, list their full name, total spending in these categories, the number of unique films they rented from these categories, and the city and country where they reside."

2.  **Unrented Films with High Inventory:**
    "Find all films that have never been rented, despite having at least 3 copies in inventory across all stores. For each such film, display its title, description, replacement cost, and the total number of copies available in inventory. Order the results by replacement cost in descending order."
"""

"""
3.  **Staff Performance by Rental Efficiency:**
    "For each staff member, calculate their total revenue generated and the average rental duration (in days) of the films they processed. Only include staff members wh
o have processed more than 100 rentals and whose average rental duration is less than 5 days. Display the staff member's full name, their store's city, total revenue, and average rental duration."

4.  **Actor Versatility and Popularity:**
    "List the top 5 actors who have appeared in films belonging to the most distinct categories. For each of these actors, provide their full name, the total number of 
films they've acted in, and the count of unique film categories they've been associated with. Order the results by the number of distinct categories in descending order."

5.  **Geographic Rental Trends by Category:**
    "For each country, determine the top 3 most rented film categories based on the total number of rentals. Display the country name, the category name, and the total rental count for that category within that country. If a country has fewer than 3 categories, list all available."

6.  **Customer Churn Analysis (Advanced):**
    "Identify customers who have not rented any film in the last 6 months but had at least 10 rentals in the 12 months prior to that 6-month period. For each such customer, list their full name, their last rental date, and the store they are primarily associated with. (Assume 'current date' for calculation is '2007-03-01')."

7.  **Film Profitability by Rating and Language:**
    "Calculate the average profit (total rental revenue minus replacement cost) for films within each MPAA rating and language combination. Only consider films that have been rented at least 5 times. Display the MPAA rating, language name, and the calculated average profit. Order the results by average profit in descending order."    

8.  **Store Performance vs. Customer Demographics:**
    "For each store, determine the average age of their active customers (assuming `create_date` is birth date for simplicity, or just use `create_date` as a proxy for 
customer tenure) and the total revenue generated. Only include stores where the average customer 'age' is less than 5 years (from `create_date` to '2007-03-01') and total revenue exceeds $10,000. Display the store ID, manager's name, average customer 'age', and total revenue."

9.  **Actors in High-Cost, Low-Rental Films:**
    "Find actors who have appeared in at least 3 films that have a replacement cost greater than $25.00 but have been rented fewer than 10 times in total. List the actor's full name, the count of such films they appeared in, and the average rental rate of those specific films. Order by the count of such films in descending order."    

10. **Peak Rental Periods and Staffing:**
    "Identify the top 5 busiest hours of the day (e.g., 10 AM, 3 PM) across all stores, based on the total number of rentals initiated. For each of these peak hours, li
st the hour, the total number of rentals, and the average number of staff members who were active (active=True) and on duty (i.e., processed a rental) during that specific hour across all stores."
"""
raw_sql_string_query = generate_sql_query(query, db)
raw_sql_query = JsonOutputParser().parse(raw_sql_string_query)["sql"]

print("=="*10)
