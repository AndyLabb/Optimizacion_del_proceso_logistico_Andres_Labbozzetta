import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(BASE_DIR, "..", "Data", "Logistica_para_entrega.xlsx")

df = pd.read_excel(file, sheet_name="Shipping")

df = df[[
    "Shipping_id",
    "Shipping_way",
    "Shipping_time"
]]

df = df.rename(columns={
    "Shipping_id": "shipping_id",
    "Shipping_way": "shipping_way",
    "Shipping_time": "shipping_time"
})

engine = create_engine(
    "mssql+pyodbc://sa:Cerro123!@localhost/Logistica_entrega_2_nueva?driver=ODBC+Driver+17+for+SQL+Server"
)

df.to_sql("Shipping", engine, if_exists="append", index=False)

print("✔ Shipping cargado correctamente.")
