import streamlit as st
from snowflake.snowpark.context import get_active_session

# Get the current credentials
session = get_active_session()

st.title("SQL Query App")

# Get user input
query = st.text_area("Enter your SQL query here:")

# Execute the query
if st.button("Execute"):
    if query:
        try:
            # Execute the query and get the results
            results = session.sql(query).collect()

            if results:
                st.write("Query results:")
                st.dataframe(results)
            else:
                st.write("Query executed successfully, but returned no results.")

        except Exception as e:
            st.error(f"Error executing query: {e}")
    else:
        st.warning("Please enter a query.")
