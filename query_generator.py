# query_generator.py

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()  # Load API key from .env file

# Initialize Gemini
genai.configure(api_key="AIzaSyALrklV9tFKNdeksJPkZY-T2w1a0bp2JnQ")

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_sql_query(prompt: str, table_info: str = "") -> str:
    system_prompt = f"""
    You are an expert SQL assistant. Convert the following natural language instruction into an SQL query.
    Assume the database schema is:
    {table_info}
    
    Natural language instruction:
    {prompt}
    """

    try:
        response = model.generate_content(system_prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {e}"
