import streamlit as st
from db import get_connection, init_db
from qr_utils import generate_table_qr

init_db()
st.header("🍴 ScanDine – Admin Dashboard")

conn = get_connection()
c = conn.cursor()

st.subheader("Create Restaurant")
restaurant_name = st.text_input("Restaurant Name")
if st.button("Create Restaurant"):
    c.execute("INSERT INTO restaurants (name) VALUES (?)", (restaurant_name,))
    conn.commit()
    st.success(f"✅ Restaurant '{restaurant_name}' created!")

st.divider()

st.subheader("Generate Table QR")
rest_id = st.number_input("Restaurant ID", min_value=1)
table_number = st.number_input("Table Number", min_value=1)
if st.button("Generate QR"):
    qr_path = generate_table_qr(rest_id, table_number)
    c.execute("INSERT INTO tables (restaurant_id, table_number, qr_path) VALUES (?, ?, ?)",
              (rest_id, table_number, qr_path))
    conn.commit()
    st.image(qr_path, caption=f"QR for Table {table_number}")
    st.success("QR Generated Successfully!")

st.divider()

st.subheader("Add Menu Item")
menu_name = st.text_input("Item Name")
menu_price = st.number_input("Price (₹)", min_value=0.0)
if st.button("Add Item"):
    c.execute("INSERT INTO menu_items (restaurant_id, name, price) VALUES (?, ?, ?)",
              (rest_id, menu_name, menu_price))
    conn.commit()
    st.success(f"🍔 {menu_name} added!")

conn.close()
