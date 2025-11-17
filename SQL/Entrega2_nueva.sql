------------------------------------------------------------
-- CREACIÓN DE BASE DE DATOS
------------------------------------------------------------

CREATE DATABASE Logistica_entrega_2_nueva;
GO

USE Logistica_entrega_2_nueva;
GO


------------------------------------------------------------
-- TABLA CUSTOMERS
------------------------------------------------------------
CREATE TABLE Customers(
    cust_id INT PRIMARY KEY,
    cust_name VARCHAR(100),
    cust_city VARCHAR(100),
    cust_country VARCHAR(100),
    cust_country_code VARCHAR(2)
);


------------------------------------------------------------
-- TABLA VENDORS
------------------------------------------------------------
CREATE TABLE Vendors(
    vendor_id INT PRIMARY KEY,
    vendor_name VARCHAR(100),
    vendor_city VARCHAR(100),
    vendor_country VARCHAR(100),
    vendor_country_code VARCHAR(2)
);


------------------------------------------------------------
-- TABLA WAREHOUSE
------------------------------------------------------------
CREATE TABLE Warehouse(
    warehouse_id VARCHAR(20) PRIMARY KEY,
    warehouse_name VARCHAR(100),
    warehouse_city VARCHAR(100),
    warehouse_country VARCHAR(100),
    warehouse_country_code VARCHAR(2)
);


------------------------------------------------------------
-- TABLA SHIPPING
------------------------------------------------------------
CREATE TABLE Shipping(
    shipping_id INT PRIMARY KEY,
    shipping_way VARCHAR(50),
    shipping_time INT
);


------------------------------------------------------------
-- TABLA ITEMS
------------------------------------------------------------
CREATE TABLE Items(
    item_id INT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    item_category VARCHAR(50),
    unit_price DECIMAL(10, 2),
    item_cost DECIMAL(10, 2),   
    vendor_id INT NOT NULL,
    FOREIGN KEY (vendor_id) REFERENCES Vendors(vendor_id)
);


------------------------------------------------------------
-- TABLA ORDERS
------------------------------------------------------------
CREATE TABLE Orders(
    order_id INT PRIMARY KEY IDENTITY(1, 1),
    cust_id INT NOT NULL,
    vendor_id INT NOT NULL,
    warehouse_id VARCHAR(20),
    shipping_id INT,
    invoice_number INT,
    order_date DATE,
    delivery_date DATE,
    order_status VARCHAR(20),
    invoice_date DATE,
    promise_deliv_date DATE,
    invoice_value DECIMAL(10,2),

    FOREIGN KEY (cust_id) REFERENCES Customers(cust_id),
    FOREIGN KEY (vendor_id) REFERENCES Vendors(vendor_id),
    FOREIGN KEY (warehouse_id) REFERENCES Warehouse(warehouse_id),
    FOREIGN KEY (shipping_id) REFERENCES Shipping(shipping_id)
);




------------------------------------------------------------
-- TABLA ORDER DETAILS
------------------------------------------------------------
CREATE TABLE Order_Details(
    order_detail_id INT PRIMARY KEY IDENTITY(1, 1),
    order_id INT,
    item_id INT,
    quantity INT,
    subtotal DECIMAL(10, 2),
    item_price DECIMAL(18, 2),
    subtotal DECIMAL(18, 2),
    quantity INT,
    order_id INT,

    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (item_id) REFERENCES Items(item_id)
);


--->si tengo error a cargar los datos y quiero borrar la info de la tabla uso

--USE master;
--USE master;
--GO
--ALTER DATABASE Logistica_entrega_2_nueva SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
--GO
--DROP DATABASE Logistica_entrega_2_nueva;
--GO



---> chequeo confirmaicon de creacion de tablas y carga de datos
SELECT name FROM sys.tables;
SELECT TOP 10 * FROM Customers;
SELECT TOP 20 * FROM Vendors;
SELECT TOP 20 * FROM Warehouse;
SELECT TOP 20 * FROM Shipping;
SELECT TOP 20 * FROM Items;
SELECT TOP 20 * FROM Orders;
SELECT TOP 20 * FROM Order_Details;



