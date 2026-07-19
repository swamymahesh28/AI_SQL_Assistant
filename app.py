import streamlit as st
from utils.ai_helper import (
    generate_sql,
    explain_sql,
    optimize_sql,
    fix_sql_errors,
)

st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🤖 AI SQL Assistant")
st.sidebar.markdown("---")

st.sidebar.header("About")
st.sidebar.info("""
AI SQL Assistant converts natural language into SQL queries.

✔ Generate SQL

✔ Explain SQL

✔ Optimize SQL

✔ Fix SQL Errors
""")

st.sidebar.markdown("---")

st.sidebar.write("### Features")
st.sidebar.success("✅ Generate SQL")
st.sidebar.success("✅ Explain SQL")
st.sidebar.success("✅ Optimize SQL")
st.sidebar.success("✅ Fix SQL Errors")

st.sidebar.markdown("---")
st.sidebar.info("This application converts business questions into SQL using AI.")

# ---------------- MAIN ----------------

st.title("🤖 AI SQL Assistant")

col1, col2, col3, col4 = st.columns(4)

col1.metric("AI Model", "Gemini")
col2.metric("Database", "MySQL")
col3.metric("Language", "Python")
col4.metric("Framework", "Streamlit")

st.markdown("""
Convert business questions into **MySQL queries** using **Google Gemini AI**.

This assistant can:

- Generate SQL
- Explain SQL
- Optimize SQL
- Fix SQL Errors
""")

st.divider()

question = st.text_area(
    "Enter your business question",
    placeholder="Example: Show top 10 customers by revenue in 2025"
)

if st.button("🚀 Generate SQL"):

    if question.strip() == "":
        st.warning("Please enter a business question.")
        st.stop()

    sql = generate_sql(question)

    st.subheader("📄 Generated SQL")
    st.code(sql, language="sql")

    # Stop if SQL generation failed
    if sql.startswith("⚠️") or sql.startswith("Error"):
        st.stop()

    st.subheader("📘 SQL Explanation")
    explanation = explain_sql(sql)
    st.write(explanation)

    st.subheader("⚡ Optimized SQL")
    optimized = optimize_sql(sql)
    st.code(optimized, language="sql")

st.divider()

st.subheader("🛠 SQL Error Fixer")

wrong_sql = st.text_area(
    "Paste SQL with errors",
    placeholder="Example: SELCT * FORM customers;"
)

if st.button("Fix SQL"):

    if wrong_sql.strip() == "":
        st.warning("Please paste an SQL query.")
        st.stop()

    corrected = fix_sql_errors(wrong_sql)

    st.subheader("Corrected SQL")
    st.code(corrected, language="sql")

st.divider()

st.caption("Developed by Swamy Mahesh | AI SQL Assistant | Python • Streamlit • Gemini API")

st.markdown("---")

st.markdown("""
<div style='text-align:center;color:gray'>
Built with ❤️ using Streamlit + Google Gemini AI<br>
Created by <b>Swamy Mahesh</b>
</div>
""", unsafe_allow_html=True)