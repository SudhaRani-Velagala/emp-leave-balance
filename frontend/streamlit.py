import streamlit as st
import requests

st.title("Employee Leave Management")

name = st.text_input("Name")
email = st.text_input("Email")
department = st.text_input("Department")

if st.button("Create Employee"):

    payload = {
        "name": name,
        "email": email,
        "department": department
    }

    response = requests.post(
        "http://127.0.0.1:8000/employees",
        json=payload
    )

    st.table(response.json())

