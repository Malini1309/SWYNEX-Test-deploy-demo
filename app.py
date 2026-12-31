import streamlit as st
import pandas as pd

st.title("Recruitment Portal - Test and Deploy Demo")

data = pd.read_csv("practice-data.csv")
st.subheader("Practice Data")
st.dataframe(data)

st.subheader("Test Status Transition")

application_id = st.text_input("Application ID")
current_status = st.selectbox("Current Status", ["open", "pending", "closed"])
new_status = st.selectbox("New Status", ["open", "pending", "closed"])
reviewer_role = st.selectbox("Reviewer Role", ["recruiter", "viewer"])

valid_transitions = {
    "open": ["pending"],
    "pending": ["closed"],
    "closed": []
}

if st.button("Update Status"):
    if not application_id:
        st.error("application_id is required")
    elif reviewer_role != "recruiter":
        st.error("Unauthorized access: Viewer cannot update status")
    elif new_status not in valid_transitions[current_status]:
        st.error(f"Invalid transition: {current_status} to {new_status}")
    else:
        st.success(f"{application_id} updated from {current_status} to {new_status}")
