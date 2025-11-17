import pandas as pd
from sqlalchemy import create_engine
import os

# ==========================
# RUTA RELATIVA PRO
# ==========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(BASE_DIR, "..", "Data", "Logistica_para_entrega.xlsx")

df = pd.read_excel(file, sheet_name="Sales")

# ==========================
# NORMALIZAR COLUMNAS
# ==========================
df.columns = df.columns.str.strip()

print("\nCOLUMNAS NORMALIZADAS:")
print(df.columns.tolist())

# ==========================
# LIMPIEZA DE MONTOS
# ==========================
def clean_money(x):
    if pd.isna(x):
        return 0.0
    if isinstance(x, str):
        x = (x.replace("$", "")
             .replace(" ", "")
             .replace(".", "")
             .replace(",", "."))
    try:
        return float(x)
    except:
        print("⚠ Error al convertir:", x)
        return 0.0

monetary_cols = ["item_cost", "item_price", "invoice_value", "profit"]
for col in monetary_cols:
    df[col] = df[col].apply(clean_money)

# ==========================
# NORMALIZAR FECHAS
# ==========================
date_cols = ["cust_ord_date", "promise_deliv_date", "invoice_date"]
for c in date_cols:
    df[c] = pd.to_datetime(df[c], errors="coerce")

# ==========================
# ORDERS
# ==========================
orders = df[[
    "cust_id",
    "cust_name",
    "cust_city",
    "cust_country",
    "cust_country_code",
    "cust_po",
    "cust_ord",
    "cust_ord_date",
    "warehouse_id",
    "invoice_numb",
    "shipping_id",
    "shipping_way",
    "shipping_time",
    "promise_deliv_date",
    "invoice_date",
    "invoice_value",
    "profit"
]].copy()

orders = orders.rename(columns={
    "cust_ord_date": "order_date",
    "invoice_numb": "invoice_number",
    "promise_deliv_date": "delivery_date"
})

orders["order_id"] = orders.index + 1

# ==========================
# ORDER DETAILS
# ==========================
details = df[[
    "cust_ord_line",
    "item_id",
    "item_name",
    "item_div",
    "vendor_id",
    "lead_time",
    "cust_order_qty",
    "item_price",
    "item_cost"
]].copy()

details["order_id"] = orders["order_id"]
details["subtotal"] = details["item_price"] * details["cust_order_qty"]

details = details.rename(columns={
    "cust_ord_line": "order_detail_id",
    "cust_order_qty": "quantity"
})

# ==========================
# CARGA A SQL
# ==========================
engine = create_engine(
    "mssql+pyodbc://sa:Cerro123!@localhost/Logistica_entrega_2_nueva?driver=ODBC+Driver+17+for+SQL+Server"
)

orders.to_sql("Orders", engine, if_exists="append", index=False)
print("✔ Orders cargados correctamente.")

details.to_sql("Order_Details", engine, if_exists="append", index=False)
print("✔ Order_Details cargados correctamente.")
