import streamlit as st
import os
import sqlite3
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()
from sql import create_database


create_database()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

prompt = [
"""
You are an expert in converting English questions to SQL query!
The SQL database has the name STUDENTS and has the following columns - NAME, CLASS, Marks, Company

Example 1:
How many entries of records are present?
SELECT COUNT(*) FROM STUDENTS;

Example 2:
Tell me all the students studying in MCom class?
SELECT * FROM STUDENTS WHERE CLASS="MCom";
"""
]

def get_response(que, prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([prompt[0], que])

    sql_query = response.text

    # ⭐ Remove markdown formatting like ```sql ```
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

    return sql_query

def read_query(sql, db):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    cursor.execute(sql)
    rows = cursor.fetchall()
    conn.close()
    return rows

# STREAMLIT UI
st.title("SQL LLM App 🤖")
question = st.text_input("Ask your question:")

if st.button("Submit"):
    sql_query = get_response(question, prompt)
    st.write("Generated SQL Query:", sql_query)

    data = read_query(sql_query, "data.db")

    st.write("Result:")
    for row in data:
        st.write(row)