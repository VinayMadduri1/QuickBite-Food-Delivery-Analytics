/* Fix delivery-time data type and retry the orders import. */

USE QuickBiteAnalytics;
GO

-- The CSV contains delivery times such as 35.0, so DECIMAL is suitable.
ALTER TABLE dbo.orders
ALTER COLUMN delivery_time_minutes DECIMAL(5, 1) NULL;
GO

-- Clears only any partial rows from the failed orders import attempt.
DELETE FROM dbo.orders;
GO

BULK INSERT dbo.orders
FROM 'C:\Users\REDMI\OneDrive\Desktop\Data Analyst project\food-delivery-analytics\data\orders.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDQUOTE = '"',
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK
);
GO

SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM dbo.customers
UNION ALL SELECT 'restaurants', COUNT(*) FROM dbo.restaurants
UNION ALL SELECT 'delivery_partners', COUNT(*) FROM dbo.delivery_partners
UNION ALL SELECT 'orders', COUNT(*) FROM dbo.orders;
