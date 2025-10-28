import qrcode, os

def generate_table_qr(restaurant_id, table_number):
    url = f"https://scandine.streamlit.app/customer_menu?restaurant={restaurant_id}&table={table_number}"
    img = qrcode.make(url)
    os.makedirs("data/qr", exist_ok=True)
    path = f"data/qr/{restaurant_id}_table_{table_number}.png"
    img.save(path)
    return path
