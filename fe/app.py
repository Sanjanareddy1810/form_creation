import streamlit as st
import requests

url = "http://127.0.0.1:8000"

st.title("Simple Login App")

option = st.selectbox("Choose", ["Sign Up", "Sign In"])

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if option == "Sign Up":
    if st.button("Sign Up"):
        res = requests.post(
            f"{url}/signup",
            json={"email": email, "password": password}
        )
        st.success(res.json()["message"])

if option == "Sign In":
    if st.button("Login"):
        res = requests.post(
            f"{url}/signin",
            json={"email": email, "password": password}
        )
        st.success(res.json()["message"])