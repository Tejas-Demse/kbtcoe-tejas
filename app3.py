import streamlit as st

st.title("Calculator")

num1 = st.number_input("Enter your 1st number", step=1)

num2 = st.number_input("Enter your 2st number", step=1)

operation = st.selectbox("Select your operation", ["Add", "Sub", "Multi", "div"])

if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
    elif operation == "Sub":
        result = num1 - num2
    elif operation == "Multi":
        result = num1 * num2
    elif operation == "div":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero is not allowed."
    st.write("Result:", result)