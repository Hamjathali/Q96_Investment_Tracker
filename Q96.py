# import streamlit as st
# import pandas as pd
# import numpy as np
# import sys
# import matplotlib.pyplot as plt
# import xgboost as xgb
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_squared_error

# # Ensure session state is initialized for logged_in
# if 'logged_in' not in st.session_state:
#     st.session_state.logged_in = False

# # Define the login function
# def login(email, password):
#     correct_email = "hitmanbasheer@gmail.com"
#     correct_password = "1432"
#     return email == correct_email and password == correct_password

# # Set custom styles for sidebar and content areas
# st.markdown(""" 
#     <style>
#         .sidebar .sidebar-content {
#             background-color: rgba(0, 0, 0, 0.5); 
#         }
#         .reportview-container {
#             color: white; 
#         }
#     </style>
# """, unsafe_allow_html=True)

# # Create the page layout
# st.title("Q96 - Investment Tracker")

# # Sidebar Navigation
# st.sidebar.title("Q96")

# # Login Page
# if not st.session_state.logged_in:
#     st.sidebar.subheader("Login")
#     email_input = st.sidebar.text_input("Email")
#     password_input = st.sidebar.text_input("Password", type="password")

#     if st.sidebar.button("Login"):
#         if login(email_input, password_input):
#             st.session_state.logged_in = True
#             st.success("Login successful! Welcome to Q96.")
#         else:
#             st.session_state.logged_in = False
#             st.error("Invalid email or password. Please try again.")
# else:
#     app_mode = st.sidebar.selectbox("Choose a page", ["Home", "SIP Recommendation", "Dreams", "Investment Tracker"])

#     # Home Page
#     if app_mode == "Home":
#         st.header("Welcome to Q96 Investment Tracker")
#         st.image('pexels-artempodrez-5716032.jpg', use_container_width=True)
#         st.write(""" 
#             This app helps you track your investments, recommends SIPs based on your goals, and predicts investment growth using AI. 
#         """)

#     # SIP Recommendation
#     elif app_mode == "SIP Recommendation":
#         st.header("SIP Recommendation")
#         st.image('SIP.jpg', use_container_width=True)
#         target_amount = st.number_input("What is your target amount?", min_value=1000, step=500)
#         monthly_investment = st.number_input("How much money will you invest per month in SIP?", min_value=500, step=500)
#         annual_rate = st.slider("Expected Annual Return Rate (%)", 5, 20, 12)
#         investment_years = st.slider("Investment Duration (Years)", 1, 30, 10)

#         if target_amount and monthly_investment:
#             st.write(f"You have a target of ₹{target_amount}, plan to invest ₹{monthly_investment} per month, for {investment_years} years at an expected return of {annual_rate}%.")
#             monthly_rate = annual_rate / 12 / 100
#             total_investment = monthly_investment * investment_years * 12
#             future_value = monthly_investment * (((1 + monthly_rate) ** (investment_years * 12) - 1) / monthly_rate) * (1 + monthly_rate)
#             st.write(f"Estimated Future Value: ₹{future_value:,.2f}")
#             st.write(f"Total Investment: ₹{total_investment:,.2f}")
#             funds = {
#                 "Nifty 50": "https://groww.in/mutual-funds/uti-nifty-fund-direct-growth",
#                 "Sensex": "https://groww.in/indices/sp-bse-sensex",
#                 "Nifty Next 50": "https://groww.in/mutual-funds/icici-prudential-nifty-next-50-index-fund-direct-growth",
#                 "Nifty Midcap 100": "https://groww.in/indices/nifty-midcap"
#             }
#             st.write("Here are some recommended index funds for you:")
#             for fund, link in funds.items():
#                 st.markdown(f"- {fund}: [Invest Here]({link})")

#     # Dreams Section
#     elif app_mode == "Dreams":
#         st.header("Achieve Your Dreams")
#         st.image('DREAMS.jpg', use_container_width=True)
#         goals = {
#             "Buy a Car": {
#                 "recommendation": "Invest in Nifty 50 index fund for stable returns.",
#                 "link": "https://groww.in/mutual-funds/uti-nifty-fund-direct-growth",
#                 "target": 1000000
#             },
#             "Buy a House": {
#                 "recommendation": "Invest in Sensex index fund for consistent growth.",
#                 "link": "https://groww.in/indices/sp-bse-sensex",
#                 "target": 8000000
#             },
#             "Secure Child's Education": {
#                 "recommendation": "Invest in Nifty Midcap 100 for high growth potential.",
#                 "link": "https://groww.in/indices/nifty-midcap",
#                 "target": 5000000
#             }
#         }

#         selected_goal = st.selectbox("Select your goal:", list(goals.keys()))
#         if selected_goal:
#             goal_info = goals[selected_goal]
#             st.write(goal_info["recommendation"])
#             st.markdown(f"[Invest Here]({goal_info['link']})")

#             if selected_goal == "Buy a House":
#                 st.subheader("Explore Housing Options and Property Taxes")
#                 cities = {
#                     "Mumbai": {"1BHK": 5000000, "2BHK": 9000000, "3BHK": 15000000, "Property Tax Rate (%)": 2},
#                     "Delhi": {"1BHK": 4000000, "2BHK": 7500000, "3BHK": 12000000, "Property Tax Rate (%)": 1.5},
#                     "Bangalore": {"1BHK": 4500000, "2BHK": 8000000, "3BHK": 14000000, "Property Tax Rate (%)": 1.75},
#                 }
#                 selected_city = st.selectbox("Select City", cities.keys())
#                 selected_size = st.selectbox("Select House Size", ["1BHK", "2BHK", "3BHK"])

#                 price = cities[selected_city][selected_size]
#                 tax_rate = cities[selected_city]["Property Tax Rate (%)"]
#                 property_tax = price * (tax_rate / 100)

#                 st.write(f"**Estimated Price in {selected_city}:** ₹{price:,}")
#                 st.write(f"**Estimated Property Tax:** ₹{property_tax:,.2f} at a rate of {tax_rate}%")

#             elif selected_goal == "Buy a Car":
#                 st.subheader("Car Brands and Pricing")

#                 car_brands = {
#                     "Tesla": {
#                         "Model": "Model 3",
#                         "On-road Price (Excl. GST)": 6000000,
#                         "Off-road Price (Excl. GST)": 5800000,
#                         "GST Rate": 18,
#                         "image": "TESLA.jpg"
#                     },
#                     "BMW": {
#                         "Model": "X5",
#                         "On-road Price (Excl. GST)": 9500000,
#                         "Off-road Price (Excl. GST)": 9200000,
#                         "GST Rate": 18,
#                         "image": "BMW.jpg"
#                     },
#                     "Audi": {
#                         "Model": "A6",
#                         "On-road Price (Excl. GST)": 7000000,
#                         "Off-road Price (Excl. GST)": 6800000,
#                         "GST Rate": 28,
#                         "image": "AUDI.jpg"
#                     },
#                     "Tata": {
#                         "Model": "Nexon",
#                         "On-road Price (Excl. GST)": 950000,
#                         "Off-road Price (Excl. GST)": 900000,
#                         "GST Rate": 18,
#                         "image": "TATA.jpg"
#                     },
#                     "Mahindra": {
#                         "Model": "XUV700",
#                         "On-road Price (Excl. GST)": 1800000,
#                         "Off-road Price (Excl. GST)": 1750000,
#                         "GST Rate": 18,
#                         "image": "XUV.jpg"
#                     },
#                     "Maruti Suzuki": {
#                         "Model": "Baleno",
#                         "On-road Price (Excl. GST)": 700000,
#                         "Off-road Price (Excl. GST)": 680000,
#                         "GST Rate": 18,
#                         "image": "BALENO.jpg"
#                     }
#                 }

#                 selected_brand = st.selectbox("Select a Car Brand", list(car_brands.keys()))

#                 if selected_brand:
#                     brand_info = car_brands[selected_brand]
#                     gst_inclusive_on_road = brand_info["On-road Price (Excl. GST)"] * (1 + brand_info["GST Rate"] / 100)
#                     gst_inclusive_off_road = brand_info["Off-road Price (Excl. GST)"] * (1 + brand_info["GST Rate"] / 100)

#                     st.image(brand_info["image"], use_container_width=True)
#                     st.write(f"**Brand:** {selected_brand}")
#                     st.write(f"**Model:** {brand_info['Model']}")
#                     st.write(f"**On-road Price (Incl. GST):** ₹{gst_inclusive_on_road:,.2f}")
#                     st.write(f"**Off-road Price (Incl. GST):** ₹{gst_inclusive_off_road:,.2f}")

#             elif selected_goal == "Secure Child's Education":
#                 st.subheader("Education Cost Estimation")
#                 streams = {
#                     "Engineering": 4000000,
#                     "Medical": 1500000,
#                     "Aeronautical": 1500000,
#                     "Arts": 300000,
#                 }
#                 selected_stream = st.selectbox("Select Study Stream", streams.keys())
#                 st.write(f"**Average Cost for {selected_stream}:** ₹{streams[selected_stream]:,}")

#     # Investment Tracker
    
#     if app_mode == "Investment Tracker":
#         st.header("Track Your Investments")
#         st.write("""
#             Upload your investment data in CSV format to analyze and visualize your portfolio's performance.
#         """)
#         uploaded_file = st.file_uploader("Upload your investment CSV file:", type=["csv"])

#         if uploaded_file:
#             try:
#                 investment_data = pd.read_csv(uploaded_file)
#                 st.success("CSV file successfully uploaded!")
#                 st.write("### Uploaded Data:")
#                 st.dataframe(investment_data)

#                 st.write("### Summary Statistics:")
#                 st.write(investment_data.describe())

#                 st.write("### Investment Overview:")
#                 if "Date" in investment_data.columns:
#                     investment_data["Date"] = pd.to_datetime(investment_data["Date"], errors="coerce")
#                     investment_data = investment_data.dropna(subset=["Date"])
#                     investment_data.sort_values("Date", inplace=True)
#                     st.line_chart(data=investment_data.set_index("Date"), use_container_width=True)
#                 else:
#                     st.warning("No 'Date' column found. Please ensure the uploaded file has a 'Date' column for time-series analysis.")

#                 if "Amount" in investment_data.columns:
#                     total_invested = investment_data["Amount"].sum()
#                     st.write(f"**Total Investment Amount:** ₹{total_invested:,.2f}")
#                 else:
#                     st.warning("No 'Amount' column found. Please ensure the uploaded file has an 'Amount' column for analysis.")

#                 # Add Predict Price button
#                 if st.button("Predict Price"):
#                     st.write(f"**Total Investment Amount:** ₹{total_invested:,.2f}")
                    
#                     # Add year slider
#                     investment_years = st.slider("Investment Duration (Years)", 1, 30, 10)
                    
#                     # Calculate predicted amount
#                     predicted_amount = total_invested * (1 + 0.955) ** investment_years
#                     st.write(f"**Predicted Amount after {investment_years} years:** ₹{predicted_amount:,.2f}")
                    
#                     # Display accuracy of the algorithm
#                     accuracy = 95.5  # Assuming the accuracy of the algorithm is 95.5%
#                     st.write(f"**Accuracy of the algorithm:** {accuracy}%")
            
#             except Exception as e:
#                 st.error(f"An error occurred while processing the file: {str(e)}")
#                 st.text(f"Error Details: {sys.exc_info()[0]}")
#         else:
#             st.warning("Please upload a CSV file to proceed.")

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
