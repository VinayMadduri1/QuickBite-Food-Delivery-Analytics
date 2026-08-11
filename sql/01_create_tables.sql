/* QuickBite database setup for Microsoft SQL Server */

CREATE DATABASE QuickBiteAnalytics;
GO

USE QuickBiteAnalytics;
GO

CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    age INT,
    gender VARCHAR(10),
    city VARCHAR(30),
    signup_date DATE
);

CREATE TABLE restaurants (
    restaurant_id VARCHAR(10) PRIMARY KEY,
    restaurant_name VARCHAR(100),
    city VARCHAR(30),
    cuisine VARCHAR(30),
    restaurant_rating DECIMAL(2, 1)
);

CREATE TABLE delivery_partners (
    delivery_partner_id VARCHAR(10) PRIMARY KEY,
    partner_rating DECIMAL(2, 1),
    vehicle_type VARCHAR(20)
);

CREATE TABLE orders (
    order_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10),
    restaurant_id VARCHAR(10),
    delivery_partner_id VARCHAR(10),
    order_date DATE,
    order_value DECIMAL(10, 2),
    discount DECIMAL(10, 2),
    delivery_fee DECIMAL(10, 2),
    food_category VARCHAR(30),
    payment_method VARCHAR(30),
    order_status VARCHAR(20),
    delivery_time_minutes DECIMAL(5, 1) NULL,
    customer_rating DECIMAL(2, 1) NULL,
    CONSTRAINT FK_orders_customers FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),
    CONSTRAINT FK_orders_restaurants FOREIGN KEY (restaurant_id)
        REFERENCES restaurants(restaurant_id),
    CONSTRAINT FK_orders_partners FOREIGN KEY (delivery_partner_id)
        REFERENCES delivery_partners(delivery_partner_id)
);

/*
Import the four original CSV files using the SSMS Import Data wizard:
1. Right-click QuickBiteAnalytics > Tasks > Import Data.
2. Choose Flat File Source and select one CSV file at a time.
3. Map it to the existing table with the same name.
4. Import customers, restaurants, delivery_partners first; import orders last.

Do not import cleaned_orders.csv into SQL Server. It is only used for Python analysis.
*/
