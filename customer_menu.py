import streamlit as st
from db import get_connection

st.header("📱 Welcome to ScanDine Menu")

restaurant_id = st.query_params.get("restaurant")
table_number = st.query_params.get("table")

if not restaurant_id or not table_number:
    st.error("Missing restaurant or table number in URL.")
    st.stop()

st.caption(f"Restaurant #{restaurant_id} • Table {table_number}")

conn = get_connection()
c = conn.cursor()
c.execute("SELECT name, price FROM menu_items WHERE restaurant_id = ?", (restaurant_id,))
menu = c.fetchall()
conn.close()

st.subheader("Menu")
selected = []
for item, price in menu:
    if st.checkbox(f"{item} – ₹{price}"):
        selected.append({"name": item, "price": price})

if st.button("Place Order"):
    if selected:
        items = ", ".join([x['name'] for x in selected])
        total = sum([x['price'] for x in selected])
        conn = get_connection()
        c = conn.cursor()
        c.execute("INSERT INTO orders (restaurant_id, table_number, items, status) VALUES (?, ?, ?, ?)",
                  (restaurant_id, table_number, items, "Pending"))
        conn.commit()
        conn.close()
        st.success(f"✅ Order placed successfully! Total ₹{total}")
    else:
        st.warning("Please select at least one item.")
