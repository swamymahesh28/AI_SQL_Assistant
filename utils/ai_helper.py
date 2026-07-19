from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


# ----------------------------------------
# Generate SQL
# ----------------------------------------
def generate_sql(question):

    prompt = f"""
You are an SQL expert.

Convert the following business question into a MySQL query.

Rules:
- Return ONLY the SQL query.
- Do NOT explain anything.
- Use MySQL syntax.

Question:
{question}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:

        error = str(e)

        if "429" in error:
            return "⚠️ API quota exceeded. Please wait a minute and try again."

        elif "10054" in error:
            return "⚠️ Network connection lost. Please check your internet and try again."

        elif "timeout" in error.lower():
            return "⚠️ Request timed out. Please try again."

        else:
            return f"⚠️ {error}"


# ----------------------------------------
# Explain SQL
# ----------------------------------------
def explain_sql(sql_query):

    prompt = f"""
You are an SQL expert.

Explain the following SQL query in simple English.

SQL:
{sql_query}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:

        error = str(e)

        if "429" in error:
            return "⚠️ API quota exceeded. Please wait a minute and try again."

        elif "10054" in error:
            return "⚠️ Network connection lost. Please try again."

        elif "timeout" in error.lower():
            return "⚠️ Request timed out. Please try again."

        else:
            return f"⚠️ {error}"


# ----------------------------------------
# Optimize SQL
# ----------------------------------------
def optimize_sql(sql_query):

    prompt = f"""
You are a senior SQL performance expert.

Optimize the following SQL query.

Rules:
- Improve performance.
- Avoid SELECT * whenever possible.
- Return ONLY the optimized SQL.
- Use MySQL syntax.

SQL:
{sql_query}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:

        error = str(e)

        if "429" in error:
            return "⚠️ API quota exceeded. Please wait a minute and try again."

        elif "10054" in error:
            return "⚠️ Network connection lost. Please try again."

        elif "timeout" in error.lower():
            return "⚠️ Request timed out. Please try again."

        else:
            return f"⚠️ {error}"


# ----------------------------------------
# Fix SQL Errors
# ----------------------------------------
def fix_sql_errors(sql_query):

    prompt = f"""
You are an SQL expert.

Fix the SQL query below.

Rules:
- Correct all syntax errors.
- Return ONLY the corrected SQL.
- Use MySQL syntax.

SQL:
{sql_query}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:

        error = str(e)

        if "429" in error:
            return "⚠️ API quota exceeded. Please wait a minute and try again."

        elif "10054" in error:
            return "⚠️ Network connection lost. Please try again."

        elif "timeout" in error.lower():
            return "⚠️ Request timed out. Please try again."

        else:
            return f"⚠️ {error}"