CREATE DATABASE sales_data_db;

USE sales_data_db;

CREATE TABLE sales (
    order_id INT PRIMARY KEY,
    customer_id VARCHAR(20),
    customer_name VARCHAR(100),
    product VARCHAR(100),
    category VARCHAR(50),
    quantity INT,
    unit_price DECIMAL(10,2),
    order_date DATE,
    total_sales DECIMAL(12,2)
);
SHOW TABLES;
DESCRIBE sales;
