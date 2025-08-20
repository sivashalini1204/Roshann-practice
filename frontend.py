# frontend_fin.py

import streamlit as st
import pandas as pd
import backend as be

st.set_page_config(layout="wide")

st.title("Financial Portfolio Tracker")

# --- Sidebar Navigation ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Manage Assets", "Transactions", "Business Insights"])

# --- Dashboard Page ---
if page == "Dashboard":
    st.header("Portfolio Dashboard")
    summary = be.get_portfolio_summary()
    st.metric("Total Portfolio Value", f"${summary.get('total_value', 0):,.2f}")
    st.metric("Total Invested", f"${summary.get('total_invested', 0):,.2f}")
    st.metric("Total Gain/Loss", f"${summary.get('total_gain_loss', 0):,.2f}")

    st.subheader("Asset Allocation")
    allocation = be.get_asset_allocation()
    if allocation:
        df_alloc = pd.DataFrame(allocation, columns=['Asset Class', 'Value'])
        st.bar_chart(df_alloc.set_index('Asset Class'))
    else:
        st.write("No assets to display.")

# --- Manage Assets Page ---
elif page == "Manage Assets":
    st.header("Manage Assets")

    # Create a new asset
    st.subheader("Add New Asset")
    asset_classes = be.get_asset_classes()
    class_options = {name: id for id, name in asset_classes}
    selected_class_name = st.selectbox("Asset Class", options=class_options.keys())
    ticker = st.text_input("Ticker Symbol")
    company = st.text_input("Company Name")
    price = st.number_input("Current Price", min_value=0.0)
    if st.button("Add Asset"):
        be.create_asset(class_options[selected_class_name], ticker, company, price)
        st.success(f"Asset {ticker} added successfully!")

    # View all assets
    st.subheader("All Assets")
    assets = be.read_assets()
    if assets:
        df_assets = pd.DataFrame(assets, columns=['ID', 'Ticker', 'Company', 'Price'])
        st.dataframe(df_assets)
    else:
        st.write("No assets to display.")

# --- Transactions Page ---
elif page == "Transactions":
    st.header("Log a Transaction")

    accounts = be.get_accounts()
    account_options = {name: id for id, name in accounts}
    selected_account_name = st.selectbox("Account", options=account_options.keys())

    assets = be.read_assets()
    asset_options = {f"{ticker} ({company})": id for id, ticker, company, price in assets}
    selected_asset_str = st.selectbox("Asset", options=asset_options.keys())


    trans_type = st.selectbox("Transaction Type", ["buy", "sell", "dividend"])
    date = st.date_input("Transaction Date")
    quantity = st.number_input("Quantity", min_value=0.0)
    price = st.number_input("Price per Unit", min_value=0.0)

    if st.button("Log Transaction"):
        be.create_transaction(
            account_options[selected_account_name],
            asset_options[selected_asset_str],
            trans_type,
            date,
            quantity,
            price
        )
        st.success("Transaction logged successfully!")

    st.header("Transaction History")
    transactions = be.read_transactions()
    if transactions:
        df_trans = pd.DataFrame(transactions, columns=['ID', 'Ticker', 'Type', 'Date', 'Quantity', 'Price', 'Total'])
        st.dataframe(df_trans)
    else:
        st.write("No transactions to display.")


# --- Business Insights Page ---
elif page == "Business Insights":
    st.header("Business Insights")
    insights = be.get_business_insights()
    st.metric("Total Number of Transactions", insights.get('total_transactions', 0))
    st.metric("Sum of All Transaction Amounts", f"${insights.get('sum_total_amount', 0):,.2f}")
    st.metric("Average Transaction Amount", f"${insights.get('avg_transaction_amount', 0):,.2f}")
    st.metric("Minimum Transaction Amount", f"${insights.get('min_transaction_amount', 0):,.2f}")
    st.metric("Maximum Transaction Amount", f"${insights.get('max_transaction_amount', 0):,.2f}")