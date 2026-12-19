# Sales Data Pipeline with Databricks Declarative Pipelines (DLT)

An end-to-end data pipeline built on Databricks with Delta Live Tables (Declarative Pipelines). It loads product, customer, and sales data (East and West regions), cleans it, upserts it into dimension and fact tables, and builds business-ready sales tables.

## Architecture
<img width="1276" height="642" alt="Screenshot 2026-12-18 194509" src="https://github.com/user-attachments/assets/e6a922fe-9f5a-4f0f-9cd2-2890f42c2e6f" />



The pipeline follows the **medallion architecture**:

| Layer | Tables | What happens |
|---|---|---|
| Source (Delta) | `products`, `customers`, `sales_east`, `sales_west` | Raw input data |
| Bronze (staging) | `products_stg`, `customers_stg`, `sales_stg` | Streaming tables that ingest the raw data. Data quality rules (expectations) are applied here |
| Enriched views | `products_enr_view`, `customers_enr_view`, `sales_enr_view` | Views that transform and prepare the data |
| Silver | `products_enr`, `customers_enr`, `sales_enr` | Streaming tables with cleaned and enriched data, updated with upserts |
| Gold | `dim_products`, `dim_customers`, `fact_sales` | Dimension and fact tables (star schema), updated with upserts |
| Business layer | `business_sales`, `customer_sales` | Materialized views that join the fact and dimension tables and aggregate the results for reporting |

## Key features

- **Append flow:** `sales_east` and `sales_west` are combined into one table, `sales_stg`.
- **Data quality (expectations):** Rules check the data in the staging tables, and bad records are handled automatically.
- **Upsert (Auto CDC):** Tables stay up to date without duplicates (insert new rows and update existing rows).
- **Star schema:** Gold has dimension tables (`dim_products`, `dim_customers`) and a fact table (`fact_sales`).
- **Automatic dependency management:** DLT finds the correct run order from the table definitions.
- **Incremental processing:** Streaming tables process only new or changed data.

## Slowly Changing Dimensions (SCD)

Dimension tables (`dim_products`, `dim_customers`) use Auto CDC to handle changes over time.

| Type | What happens | Example |
|---|---|---|
| SCD Type 1 | The old value is overwritten. No history is kept | A customer moves from Columbus to Austin, and only Austin is stored |
| SCD Type 2 | The old row is closed and a new row is added. History is kept | Both rows are stored, with `__START_AT` and `__END_AT` columns showing when each was valid |

## Business tables

- `business_sales`: total sales by region and category.
- `customer_sales`: total spent, number of orders, and average order value per customer and region.
