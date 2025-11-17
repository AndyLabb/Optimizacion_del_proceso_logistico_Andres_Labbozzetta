import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(BASE_DIR, "..", "Data", "Logistica_para_entrega.xlsx")

df = pd.read_excel(file, sheet_name="Vendor")

df = df[[
    "vendor_id",
    "vendor_name",
    "vendor_city",
    "vendor_country",
    "vendor_country_code"
]]

engine = create_engine(
    "mssql+pyodbc://sa:Cerro123!@localhost/Logistica_entrega_2_nueva?driver=ODBC+Driver+17+for+SQL+Server"
)

df.to_sql("Vendors", engine, if_exists="append", index=False)

print("✔ Vendors cargados correctamente.")
