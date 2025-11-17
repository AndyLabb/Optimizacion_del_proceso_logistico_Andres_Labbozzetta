import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(BASE_DIR, "..", "Data", "Logistica_para_entrega.xlsx")

df = pd.read_excel(file, sheet_name="Customer")

df = df[[
    "cust_id",
    "cust_name",
    "cust_city",
    "cust_country",
    "cust_country_code"
]]

engine = create_engine(
    "mssql+pyodbc://sa:Cerro123!@localhost/Logistica_entrega_2_nueva?driver=ODBC+Driver+17+for+SQL+Server"
)

df.to_sql("Customers", engine, if_exists="append", index=False)

print("✔ Customers cargados correctamente.")
