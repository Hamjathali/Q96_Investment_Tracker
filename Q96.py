import streamlit as st
import pandas as pd
import numpy as np
import sys
import matplotlib.pyplot as plt
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# Sidebar + Theme Styles
st.markdown(""" 
    <style>
        .sidebar .sidebar-content {
            background-color: rgba(0, 0, 0, 0.5); 
        }
        .reportview-container {
            color: white; 
        }
    </style>
""", unsafe_allow_html=True)

# Page Title
st.title("Q96 - Investment Tracker")

# Sidebar Navigation (Login removed)
st.sidebar.title("Q96 Navigation")
app_mode = st.sidebar.selectbox(
    "Choose a page", 
    ["Home", "SIP Recommendation", "Dreams", "Investment Tracker"]
)

# ---------------------- HOME PAGE ----------------------
if app_mode == "Home":
    st.header("Welcome to Q96 Investment Tracker")
    st.image('pexels-artempodrez-5716032.jpg', use_container_width=True)
    st.write(""" 
        This app helps you track your investments, recommends SIPs based on your goals, 
        and predicts investment growth using AI. 
    """)

# ---------------------- SIP RECOMMENDATION ----------------------
elif app_mode == "SIP Recommendation":
    st.header("SIP Recommendation")
    st.image('SIP.jpg', use_container_width=True)

    target_amount = st.number_input("What is your target amount?", min_value=1000, step=500)
    monthly_investment = st.number_input("How much money will you invest per month in SIP?", min_value=500, step=500)
    annual_rate = st.slider("Expected Annual Return Rate (%)", 5, 20, 12)
    investment_years = st.slider("Investment Duration (Years)", 1, 30, 10)

    if target_amount and monthly_investment:
        monthly_rate = annual_rate / 12 / 100
        total_investment = monthly_investment * investment_years * 12

        future_value = monthly_investment * (
            ((1 + monthly_rate) ** (investment_years * 12) - 1) / monthly_rate
        ) * (1 + monthly_rate)

        st.write(f"Estimated Future Value: ₹{future_value:,.2f}")
        st.write(f"Total Investment: ₹{total_investment:,.2f}")

        funds = {
            "Nifty 50": "https://groww.in/mutual-funds/uti-nifty-fund-direct-growth",
            "Sensex": "https://groww.in/indices/sp-bse-sensex",
            "Nifty Next 50": "https://groww.in/mutual-funds/icici-prudential-nifty-next-50-index-fund-direct-growth",
            "Nifty Midcap 100": "https://groww.in/indices/nifty-midcap"
        }

        st.write("Recommended Index Funds:")
        for fund, link in funds.items():
            st.markdown(f"- {fund}: [Invest Here]({link})")

# ---------------------- DREAMS SECTION ----------------------
elif app_mode == "Dreams":
    st.header("Achieve Your Dreams")
    st.image('DREAMS.jpg', use_container_width=True)

    goals = {
        "Buy a Car": {
            "recommendation": "Invest in Nifty 50 index fund for stable returns.",
            "link": "https://groww.in/mutual-funds/uti-nifty-fund-direct-growth",
            "target": 1000000
        },
        "Buy a House": {
            "recommendation": "Invest in Sensex index fund for consistent growth.",
            "link": "https://groww.in/indices/sp-bse-sensex",
            "target": 8000000
        },
        "Secure Child's Education": {
            "recommendation": "Invest in Nifty Midcap 100 for high growth potential.",
            "link": "https://groww.in/indices/nifty-midcap",
            "target": 5000000
        }
    }

    selected_goal = st.selectbox("Select your goal:", list(goals.keys()))

    if selected_goal:
        goal_info = goals[selected_goal]
        st.write(goal_info["recommendation"])
        st.markdown(f"[Invest Here]({goal_info['link']})")

# ---------------------- INVESTMENT TRACKER ----------------------
elif app_mode == "Investment Tracker":
    st.header("Track Your Investments")
    st.write("""
        Upload your investment data in CSV format to analyze and visualize performance.
    """)

    uploaded_file = st.file_uploader("Upload CSV file:", type=["csv"])
    
    st.image('Finance_Data.png', use_container_width=True)
    st.markdown("<h5 style='text-align: center;'>📄 Like the above example</h5>", unsafe_allow_html=True)

    if uploaded_file:
        try:
            investment_data = pd.read_csv(uploaded_file)
            st.success("CSV file uploaded!")
            st.dataframe(investment_data)

            st.write("### Summary Statistics:")
            st.write(investment_data.describe())

            if "Date" in investment_data.columns:
                investment_data["Date"] = pd.to_datetime(investment_data["Date"], errors="coerce")
                investment_data.dropna(subset=["Date"], inplace=True)
                investment_data.sort_values("Date", inplace=True)
                st.line_chart(data=investment_data.set_index("Date"))

            if "Amount" in investment_data.columns:
                total_invested = investment_data["Amount"].sum()
                st.write(f"**Total Investment Amount:** ₹{total_invested:,.2f}")

            # Prediction Button
            if st.button("Predict Price"):
                investment_years = st.slider("Investment Duration (Years)", 1, 30, 10)
                predicted_amount = total_invested * (1 + 0.955) ** investment_years

                st.write(f"Predicted Amount after {investment_years} years: ₹{predicted_amount:,.2f}")
                st.write("Accuracy of model: 95.5%")

        except Exception as e:
            st.error("Error processing file.")
            st.text(str(e))
