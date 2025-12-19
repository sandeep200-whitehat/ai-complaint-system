import streamlit as st
import pandas as pd
from ai_logic import analyze_complaint
from data_store import save_complaint

st.set_page_config(page_title="Indian Post AI Complaint System", layout="wide")

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

# ---------------- LOGIN PAGE ----------------
if not st.session_state.logged_in:
    st.title("📮 Indian Post Complaint System")

    login_role = st.selectbox("Login as", ["User", "Admin"])

    if login_role == "Admin":
        admin_pass = st.text_input("Enter Admin Password", type="password")

        if st.button("Login"):
            if admin_pass == "admin123":   # hackathon password
                st.session_state.logged_in = True
                st.session_state.role = "Admin"
                st.success("Admin login successful")
            else:
                st.error("Incorrect admin password")

    else:  # User login
        if st.button("Login as User"):
            st.session_state.logged_in = True
            st.session_state.role = "User"

# ---------------- USER DASHBOARD ----------------
elif st.session_state.role == "User":
    st.title("👤 User Complaint Portal")

    complaint = st.text_area(
        "Enter your complaint",
        placeholder="Example: My speed post parcel is delayed.",
        key="user_complaint"
    )

    if st.button("Submit Complaint"):
        if complaint.strip() == "":
            st.warning("Please enter a complaint.")
        else:
            sentiment, urgency, category, response = analyze_complaint(complaint)
            save_complaint(complaint, sentiment, urgency, category)

            st.subheader("🔍 Complaint Analysis")
            st.write("**Category:**", category)
            st.write("**Sentiment:**", sentiment)

            if urgency == "High":
                st.error("Urgency: High")
            elif urgency == "Medium":
                st.warning("Urgency: Medium")
            else:
                st.success("Urgency: Low")

            st.success(response)
          #  st.session_state.user_complaint = ""

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None

# ---------------- ADMIN DASHBOARD ----------------
elif st.session_state.role == "Admin":
    st.title("🛡️ Admin Dashboard – Indian Post")

    try:
        df = pd.read_csv("complaints.csv")

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Complaints", len(df))
        col2.metric("High Urgency", len(df[df["Urgency"] == "High"]))
        col3.metric("Delivery Issues", len(df[df["Category"] == "Delivery Issue"]))

        st.subheader("📊 Complaints by Category")
        st.bar_chart(df["Category"].value_counts())

        st.subheader("📋 All Complaints")
        st.dataframe(df)

    except:
        st.warning("No complaints available")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
