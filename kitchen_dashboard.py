import streamlit as st
from db import get_connection

st.header("👨‍🍳 Kitchen Dashboard")

conn = get_connection()
c = conn.cursor()
c.execute("SELECT id, restaurant_id, table_number, items, status FROM orders WHERE status != 'Served'")
orders = c.fetchall()

for oid, rid, tid, items, status in orders:
    with st.expander(f"Table {tid} • {status}"):
        st.write(f"Items: {items}")
        new_status = st.selectbox("Update Status", ["Pending", "Cooking", "Ready", "Served"],
                                  index=["Pending", "Cooking", "Ready", "Served"].index(status), key=oid)
        if st.button(f"Update #{oid}", key=f"btn_{oid}"):
            c.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, oid))
            conn.commit()
            st.success("✅ Status updated!")

conn.close()
