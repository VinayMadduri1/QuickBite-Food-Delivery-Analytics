# QuickBite Power BI Dashboard

## 1. Load data

In Power BI Desktop, select **Get data > Text/CSV** and load these files from the `data` folder:

- `customers.csv`
- `restaurants.csv`
- `delivery_partners.csv`
- `orders.csv`

Do not load `cleaned_orders.csv`; it was created for the Python analysis.

In Power Query, set `signup_date` and `order_date` to the **Date** data type. Then choose **Close & Apply**.

## 2. Create relationships

In Model view, create these one-to-many relationships. The first table is the **one** side.

| From | Column | To | Column |
|---|---|---|---|
| customers | customer_id | orders | customer_id |
| restaurants | restaurant_id | orders | restaurant_id |
| delivery_partners | delivery_partner_id | orders | delivery_partner_id |

Keep cross-filter direction as **Single**.

## 3. Create measures

Select the `orders` table, choose **New measure**, and add the measures in `quickbite_measures.dax` one at a time.

## 4. Build one dashboard page

Use a 16:9 canvas and title it **QuickBite Food Delivery Analytics Dashboard**.

### Top KPI cards

Create seven Card visuals with:

1. Total Orders
2. Total Revenue
3. Average Order Value
4. Total Customers
5. Cancellation Rate
6. Average Delivery Time
7. Average Customer Rating

Format Total Revenue and Average Order Value as **Indian Rupee (₹)**. Format Cancellation Rate as a percentage with two decimal places.

### Charts

| Visual | Fields | Helpful formatting |
|---|---|---|
| Line chart: Monthly Revenue Trend | X-axis: `orders[order_date]` (Month); Y-axis: `Total Revenue` | Use a single orange line and sort oldest to newest. |
| Bar chart: Orders by City | Y-axis: `customers[city]`; X-axis: `Total Orders` | Sort descending. |
| Bar chart: Revenue by Food Category | Y-axis: `orders[food_category]`; X-axis: `Total Revenue` | Sort descending. |
| Bar chart: Top 10 Restaurants | Y-axis: `restaurants[restaurant_name]`; X-axis: `Total Revenue` | Add a Top N visual filter: Top 10 by Total Revenue. |
| Donut chart: Delivered vs Cancelled Orders | Legend: `orders[order_status]`; Values: `Total Orders` | Use green for Delivered and red for Cancelled. |
| Donut chart: Payment Method Distribution | Legend: `orders[payment_method]`; Values: `Total Orders` | Turn on percentage labels. |

### Slicers

Add four dropdown slicers at the top or left side:

- `orders[order_date]`
- `customers[city]`
- `orders[food_category]`
- `orders[order_status]`

## 5. Suggested page layout

```text
Title + Date / City / Food Category / Order Status slicers
KPI cards: Orders | Revenue | AOV | Customers | Cancellation | Delivery Time | Rating
Monthly Revenue Trend                     | Delivered vs Cancelled
Orders by City                            | Payment Method Distribution
Revenue by Food Category                  | Top 10 Restaurants
```

Save the report as `QuickBite_Food_Delivery_Analytics.pbix` inside this `powerbi` folder.
