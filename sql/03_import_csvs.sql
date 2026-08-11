/*
Load QuickBite CSV files directly into the existing SQL Server tables.

Run this file only once, after 01_create_tables.sql.
If you rerun it after a successful import, primary-key errors will occur because
the rows are already present.
*/

USE QuickBiteAnalytics;
GO

BULK INSERT dbo.customers
FROM 'C:\Users\REDMI\OneDrive\Desktop\Data Analyst project\food-delivery-analytics\data\customers.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDQUOTE = '"',
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK
);
GO

BULK INSERT dbo.restaurants
FROM 'C:\Users\REDMI\OneDrive\Desktop\Data Analyst project\food-delivery-analytics\data\restaurants.csv'
WITH (
    FORMAT = 'CSV', FIRSTROW = 2, FIELDQUOTE = '"',
    FIELDTERMINATOR = ',', ROWTERMINATOR = '0x0a', TABLOCK
);
GO

BULK INSERT dbo.delivery_partners
FROM 'C:\Users\REDMI\OneDrive\Desktop\Data Analyst project\food-delivery-analytics\data\delivery_partners.csv'
WITH (
    FORMAT = 'CSV', FIRSTROW = 2, FIELDQUOTE = '"',
    FIELDTERMINATOR = ',', ROWTERMINATOR = '0x0a', TABLOCK
);
GO

-- Orders must be loaded last because they reference the other three tables.
BULK INSERT dbo.orders
FROM 'C:\Users\REDMI\OneDrive\Desktop\Data Analyst project\food-delivery-analytics\data\orders.csv'
WITH (
    FORMAT = 'CSV', FIRSTROW = 2, FIELDQUOTE = '"',
    FIELDTERMINATOR = ',', ROWTERMINATOR = '0x0a', TABLOCK
);
GO

-- Verify that all rows were loaded.
SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM dbo.customers
UNION ALL SELECT 'restaurants', COUNT(*) FROM dbo.restaurants
UNION ALL SELECT 'delivery_partners', COUNT(*) FROM dbo.delivery_partners
UNION ALL SELECT 'orders', COUNT(*) FROM dbo.orders;
