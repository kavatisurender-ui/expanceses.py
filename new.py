import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="Expense Tracker")
st.title("Expense Tracker")

FILE = "expenses.csv"

if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Date", "Category", "Note", "Amount"])
    df.to_csv(FILE, index=False)

try:
    df = pd.read_csv(FILE)
except:
    df = pd.DataFrame(columns=["Date", "Category", "Note", "Amount"])
    df.to_csv(FILE, index=False)

if df.empty:
    df = pd.DataFrame(columns=["Date", "Category", "Note", "Amount"])
else:
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)

st.subheader("Add Expense")
col1, col2 = st.columns(2)
with col1:
    exp_date = st.date_input("Date", date.today())
    category = st.selectbox("Category", ["Food", "Travel", "College", "Shopping", "Recharge", "Others"])
with col2:
    note = st.text_input("Note (Ex: Biryani, Bus ticket)")
    amount = st.number_input("Amount Rs", min_value=1, step=10)

if st.button("Add Expense"):
    if note.strip() == "":
        st.warning("Note pettu ra!")
    else:
        new_row = pd.DataFrame([[exp_date, category, note, amount]], columns=["Date", "Category", "Note", "Amount"])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(FILE, index=False)
        st.success("Added ra!")
        st.rerun()

st.divider()
st.subheader("Dashboard")

if len(df) == 0:
    st.info("Inka em expenses levu. Paine add chey!")
else:
    total = df["Amount"].sum()
    st.metric("Total Kharchu", f"Rs {total}")

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Category Wise**")
        st.bar_chart(df.groupby("Category")["Amount"].sum())
    with col2:
        st.write("**All Expenses**")
        st.dataframe(df, use_container_width=True)

    st.subheader("Delete Expense")
    options = df["Note"].astype(str) + " - Rs " + df["Amount"].astype(str)
    to_delete = st.selectbox("Edi delete cheyali?", options)
    if st.button("Delete"):
        idx = df[options == to_delete].index[0]
        df = df.drop(idx)
        df.to_csv(FILE, index=False)
        st.success("Delete ayipoyindhi!")
        st.rerun()
