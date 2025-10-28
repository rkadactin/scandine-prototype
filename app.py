import streamlit as st
from streamlit_option_menu import option_menu
import admin_dashboard
import customer_menu
import kitchen_dashboard

st.set_page_config(page_title="ScanDine", layout="wide")

page = option_menu(
    "ScanDine",
    ["Admin Dashboard", "Customer Menu", "Kitchen Dashboard"],
    icons=["gear", "list", "chef-hat"],
    orientation="horizontal"
)

if page == "Admin Dashboard":
    admin_dashboard
elif page == "Customer Menu":
    customer_menu
else:
    kitchen_dashboard
