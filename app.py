import streamlit as st

from assistant import ToolCallingAssistant

st.title("Maintenance Cost Assistant")
st.caption("Try: calculate downtime for 5 hours at 2000 per hour")
query = st.text_area("Enter your request")

if st.button("Submit"):
    if not query.strip():
        st.warning("Please enter a request.")
    else:
        response = ToolCallingAssistant().handle(query.strip())
        st.write(response["message"])
        if response["tool_result"]:
            st.json(response["tool_result"])
