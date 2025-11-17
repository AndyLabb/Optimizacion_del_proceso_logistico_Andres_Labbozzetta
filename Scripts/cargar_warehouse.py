import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(BASE_DIR, "..", "Data", "Logistica_para_entrega.xlsx")

df = pd.read_excel(file, sheet_name="Warehouse")

df = df.rename(columns={
    "warehose_id": "warehouse_id",     # si tu Excel tiene mal escrito "warehouse"
    "warehose_name": "warehouse_name",
    "warehose_city": "warehouse_city",
    "warehose_country": "warehouse_country",
    "warehose_country_code": "warehouse_country_code"
})

df = df[[
    "warehouse_id",
    "warehouse_name",
    "warehouse_city",
    "warehouse_country",
    "warehouse_country_code"
]]

engine = create_engine(
    "mssql+pyodbc://sa:Cerro123!@localhost/Logistica_entrega_2_nueva?driver=ODBC+Driver+17+for+SQL+Server"
)

df.to_sql("Warehouse", engine, if_exists="append", index=False)

print("✔ Warehouse cargados correctamente.")
