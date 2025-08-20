# app.py

import streamlit as st
from query_generator import generate_sql_query

st.set_page_config(page_title="Text to SQL Generator", page_icon="🧠")

st.title("🧠 Text to SQL Query Generator")
st.markdown("Enter a natural language instruction, and I'll convert it into an SQL query.")

prompt = st.text_area("Enter your instruction", height=150)
table_info = st.text_area("Optional: Describe your database schema", 
                          value="Table employees(id, name, department, join_date, salary)", 
                          height=100)

if st.button("Generate SQL"):
    if not prompt.strip():
        st.warning("Please enter an instruction.")
    else:
        with st.spinner("Generating SQL..."):
            query = generate_sql_query(prompt, table_info)
        st.code(query, language='sql')
