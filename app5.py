import streamlit as st

st.set_page_config(page_title="Registration Form")
st.title("Student Registration Form")

# Create Form
with st.form("student_form"):
    name = st.text_input("Enter Full Name")
    age = st.number_input("Enter Age", min_value=1, max_value=100, step=1)
    email = st.text_input("Enter Email")
    gender = st.radio("Select Gender", ["Male", "Female", "Other"])
    course = st.selectbox("Select Course",["Python", "Django", "Data Science", "Machine Learning"])
    agree = st.checkbox("I agree to terms and conditions")
    submit = st.form_submit_button("Register")

# After Submit
if submit:
    if name and email and agree:
        st.success("Registration Successful ✅")
        st.write("### Submitted Details:")
        st.write("Name:", name)
        st.write("Age:", age)
        st.write("Email:", email)
        st.write("Gender:", gender)
        st.write("Course:", course)
    else:
        st.error("Please fill all required fields and accept terms.")