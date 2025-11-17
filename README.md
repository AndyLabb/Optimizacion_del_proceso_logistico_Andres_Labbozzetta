# 📦 Optimización del Proceso Logístico – Andrés Labbozzetta  
**Curso:** Data Analytics – CoderHouse  
**Comisión:** 95455  
**Entrega 2 – Modelo de Datos + Documentación + Scripts de Carga**  

---

# 📌 1. Introducción

Este proyecto forma parte de la Entrega 2 del curso de Data Analytics de CoderHouse.  
Incluye:

- Modelado de datos (DER)
- Scripts de normalización y carga a SQL Server
- Documentación del objetivo, alcance y uso del dataset
- Diagramas y estructura del modelo relacional
- Preparación del entorno para análisis avanzado y Machine Learning

---

# ⚠️ 2. Aclaración importante: primera versión del proyecto equivocada

La versión inicial del proyecto fue planteada únicamente usando datos geográficos (clientes, ciudades y países).  
Ese enfoque resultó incorrecto, ya que el dataset real contenía:

- ventas  
- costos  
- tiempos  
- proveedores  
- productos  
- órdenes  

📌 Por este motivo el proyecto fue replanteado, integrando todas las dimensiones logísticas.

---

# 🎯 3. Objetivo del Proyecto (versión final)

> Optimizar la estrategia logística y comercial mediante el análisis integral de ventas, costos,
> lead times, inventario y performance de proveedores, utilizando técnicas modernas de
> analítica y preparando el dataset para posibles aplicaciones de IA y Machine Learning.

---

# 📌 4. Alcance

### ✔ Incluido
- Normalización del dataset
- Modelo relacional (DER)
- Construcción de 7 tablas
- Scripts de carga en Python
- Rutas relativas listas para GitHub
- Documentación técnica

### ❌ Excluido
- ETL productivo
- Integración ERP/WMS
- Modelos ML entrenados

---

# 🧩 5. Modelo Entidad–Relación (DER)

Disponible en:
/DER/Diagrama_Entrega2.png

# 📂 6. Estructura del Proyecto

Optimizacion_del_proceso_logistico_Andres_Labbozzetta/
│
├── Data/
│ └── Logistica_para_entrega.xlsx
│
├── Docs/
│ └── OPTIMIZACIÓN DEL PROCESO LOGÍSTICO.pdf
│
├── DER/
│ └── Diagrama_Entrega2.png
│
├── Scripts/
│ ├── cargar_items.py
│ ├── cargar_sales.py
│ ├── cargar_customers.py
│ ├── cargar_vendors.py
│ ├── cargar_shipping.py
│ └── cargar_warehouse.py
│
└── SQL/
└── Entrega2_nueva.sql


---

# 🔧 7. Scripts de Carga (Python)

Todos los scripts usan rutas relativas:

```python
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(BASE_DIR, "..", "Data", "Logistica_para_entrega.xlsx")

Tablas cargadas:
ScriptTabla / Función
cargar_customers.py - Customers
cargar_vendors.py - Vendors
cargar_items.py - Items
cargar_warehouse.py - Warehouses
cargar_shipping.py - Shipping
cargar_sales.py - Orders + Order_Details

Dependencias:
pip install pandas sqlalchemy pyodbc


🖥️ 8. Ejecución de los scripts
Ejecutar desde la raíz del proyecto.
✔ Ejecución individual
python Scripts/cargar_items.py

✔ Orden recomendado (todas las tablas)
python Scripts/cargar_customers.py
python Scripts/cargar_vendors.py
python Scripts/cargar_items.py
python Scripts/cargar_warehouse.py
python Scripts/cargar_shipping.py
python Scripts/cargar_sales.py

Salida esperada:
✔ Items cargados correctamente.
✔ Orders cargados correctamente.
✔ Order_Details cargados correctamente.


📈 9. Preparación para análisis avanzado y ML
Modelo listo para:


Predicción de lead times


Segmentación de clientes e ítems


Análisis de rentabilidad


Forecast de demanda


Evaluación de proveedores



👤 10. Autor
Andrés Labbozzetta
Entrega académica – CoderHouse – Data Analytics

---

