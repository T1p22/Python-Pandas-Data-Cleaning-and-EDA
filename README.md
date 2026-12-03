# Customer Spend & Campaign Conversion Analysis (Food Marketing)

## Business Objective
Analyze customer demographics, purchasing channels, and historical campaign responses to identify which customer segments drive the highest revenue and which respond best to promotional campaigns.

## Dataset & Scope
* **Grain:** One row per customer record.
* **Features Analyzed:** Age, income, education level, marital status, household size (children/teens at home), channel spend (in-store, catalog, web), and campaign acceptance rates.
* **Tools Used:** Python, Pandas, Jupyter Notebook.

## Data Cleaning & Exploratory Workflow
* Inspected schema, data types, and missing values; standardized demographic categories for consistent grouping.
* Engineered age brackets and household composition segments to isolate spending and conversion patterns.
* Aggregated total spend and campaign acceptance rates across demographic and purchasing-channel dimensions using Pandas `groupby` operations.

## Key Findings
* **High-Spend vs. High-Conversion Age Split:** Customers aged **30–70** generate the highest total spend and purchase volume, though they accept promotional campaigns at a lower rate. Conversely, customers aged **21–39** and **70+** show the highest statistical campaign acceptance rates.
* **Channel Performance Trade-Off:** **In-store** shoppers spend the most per transaction/volume, whereas **catalog** shoppers convert on promotional campaigns at the highest rate.
* **Household Composition:** Customers with **no children or fewer dependents** consistently outspend larger households.
* **Marital Status:** **Married, single, and partnered ("Together")** customers account for the vast majority of total revenue compared to other marital segments.
* **Education Impact:** Education level showed **no statistically meaningful impact** on spend or campaign response, indicating it is not a useful targeting filter.

## Business Recommendations
1. **Protect Core Revenue (Retention & Margin):** Focus high-margin product targeting on middle-aged, higher-income earners with no children at home.
2. **Optimize Channel Allocation:** Apply a **40 / 30 / 30 channel split** across primary acquisition and retention platforms to balance high-volume in-store spend with high-converting catalog outreach.
3. **Expand Top-of-Funnel Acquisition:** Target the **21–39** and **70+** age brackets with promotional campaigns to capture higher conversion rates and build long-term customer volume.
4. **Simplify Ad Targeting:** Remove education-level segmentation from campaign filters to reduce targeting overhead without sacrificing conversion performance.
