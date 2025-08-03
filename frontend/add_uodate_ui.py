import streamlit as st
from datetime import datetime
import requests


API_URL = "http://localhost:8000"


def add_update_tab():
    selected_date = st.date_input("Enter Date", datetime(2024, 8, 1), label_visibility="collapsed")

        # Fetch existing expenses from backend
    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200:
        existing_expenses = response.json()
    else:
        st.info("No expenses found for the selected date.")
        existing_expenses = []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]    

        # Expense entry form
    with st.form(key="expense_form"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.subheader("Amount")
            with col2:
                st.subheader("Category")
            with col3:
                st.subheader("Notes")

            for i in range(5):
                # Pre-fill if data exists, else use defaults
                if i < len(existing_expenses):
                    amount = existing_expenses[i].get('amount', 0.0)
                    category = existing_expenses[i].get('category', "Shopping").capitalize()
                    notes = existing_expenses[i].get('notes', "")
                else:
                    amount = 0.0
                    category = "Shopping"
                    notes = ""

                # If category is not found (just in case), fallback to index 0
                try:
                    category_index = categories.index(category)
                except ValueError:
                    category_index = 0

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.number_input("Amount", min_value=0.0, step=1.0, value=amount, key=f"amount_{i}", label_visibility="collapsed")
                with col2:
                    st.selectbox("Category", options=categories, index=category_index, key=f"category_{i}", label_visibility="collapsed")
                with col3:
                    st.text_input("Notes", value=notes, key=f"notes_{i}", label_visibility="collapsed")

            # ✅ Submit button MUST be outside the loop
            submit_button = st.form_submit_button("Submit")

    if submit_button:
            new_expenses = []
            for i in range(5):
                amount = st.session_state[f"amount_{i}"]
                category = st.session_state[f"category_{i}"]
                notes = st.session_state[f"notes_{i}"]
                if amount > 0:
                    new_expenses.append({
                        "amount": amount,
                        "category": category,
                        "notes": notes
                    })

            if new_expenses:
                post_response = requests.post(f"{API_URL}/expenses/{selected_date}", json=new_expenses)
                if post_response.status_code == 200:
                    st.success("Expenses updated successfully!")
                else:
                    st.error("Failed to update expenses.")
            else:
                st.warning("No valid expenses entered.")
