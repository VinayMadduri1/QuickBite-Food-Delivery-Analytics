# QuickBite Food Delivery Analytics

A beginner-friendly data analytics project for the fictional Indian food-delivery company **QuickBite**. It demonstrates data generation, cleaning and exploratory analysis with Python, SQL Server business analysis, and a Power BI KPI dashboard.

## Tools used

- Python: Pandas, Matplotlib, Seaborn
- SQL Server and SQL Server Management Studio (SSMS)
- Power BI Desktop

## Dataset

The dataset is fictional and reproducible. It contains 15,000 food-delivery orders from January 2024 to December 2025 across Hyderabad, Bangalore, Chennai, Mumbai, Delhi, Pune, Vijayawada, and Visakhapatnam.

| Table | Rows | Description |
|---|---:|---|
| customers | 4,000 | Customer profile and signup details |
| restaurants | 48 | Restaurant, city, cuisine, and rating |
| delivery_partners | 600 | Delivery partner rating and vehicle type |
| orders | 15,000 | Order value, discounts, payment, status, delivery time, and rating |

## Project structure

```text
food-delivery-analytics/
├── data/                 # Original CSV files and cleaned_orders.csv
├── python/               # Dataset generation, cleaning, EDA, and charts
├── sql/                  # SQL Server table, import, and business-query scripts
├── powerbi/              # DAX measures and dashboard build guide
└── README.md
```

## Python workflow

1. Generate the data:

```powershell
py -m pip install pandas numpy matplotlib seaborn
py python\generate_dataset.py
```

2. Clean and analyze it:

```powershell
py python\clean_and_analyze.py
```

The analysis checks missing values and duplicates, cleans text fields, creates a `net_revenue` field for delivered orders, saves `cleaned_orders.csv`, and creates six charts in `python/outputs/`.

## SQL Server workflow

1. Run `sql/01_create_tables.sql` to create the `QuickBiteAnalytics` database and tables.
2. Run `sql/03_import_csvs.sql` to load the CSV files.
3. If the orders import shows a delivery-time conversion error, run `sql/04_fix_and_import_orders.sql`.
4. Run `sql/02_business_queries.sql` to answer 15 business questions.

The SQL analysis uses `SELECT`, `WHERE`, `GROUP BY`, `ORDER BY`, `JOIN`, `CASE WHEN`, a CTE, and `ROW_NUMBER()`.

## Power BI

Load the four original CSV files (`customers`, `restaurants`, `delivery_partners`, and `orders`) and create relationships from each dimension table to `orders`.

Use the DAX formulas in `powerbi/quickbite_measures.dax` to create KPI cards for total orders, total revenue, average order value, total customers, cancellation rate, average delivery time, and average customer rating. See `powerbi/quickbite_powerbi_guide.md` for the dashboard steps.

## Business insights from the generated data

- Delivered-order revenue was **₹60,16,245.42**.
- Hyderabad had the most orders (**2,716**), followed by Mumbai (**2,456**).
- South Indian food produced the highest revenue (**₹10,51,733.55**).
- UPI was the most-used payment method with **6,472 orders**.
- The cancellation rate was **8.04%**.
- Mumbai had the slowest average delivery time (**38.01 minutes**); Bangalore was next at **35.90 minutes**.
- Hyderabad Spice Kitchen was the top revenue-generating restaurant (**₹1,93,066.41**).

## Note

This project uses synthetic data for learning and portfolio purposes only.
