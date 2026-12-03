# IMDb Movie Genre Profitability & Popularity Analysis

## Business Objective
Evaluate historical IMDb movie performance across genres to identify which genres generate the highest profitability and audience popularity, and test whether production budgets strongly correlate with financial returns.

## Dataset & Scope
* **Grain:** One row per movie record.
* **Features Analyzed:** Release year, genre(s), production budget, gross revenue, net profit / ROI, and audience popularity / IMDb ratings.
* **Tools Used:** Python, Pandas, Jupyter Notebook.

## Data Cleaning & Exploratory Workflow
* Inspected schema, handled missing budget/revenue records, and standardized multi-genre string fields for accurate category grouping.
* Engineered net profit and return-on-investment (ROI) metrics to compare financial efficiency across different budget tiers.
* Aggregated profitability, popularity, and release trends by genre using Pandas `groupby` operations and tested linear relationships between budget, revenue, and popularity.

## Key Findings
* **Most Profitable Genres:** [Insert top 2–3 genres by total profit or ROI from your notebook] led overall financial returns.
* **Most Popular Genres:** [Insert top 2–3 genres by popularity/rating] consistently captured the highest audience engagement over time.
* **Budget vs. Performance Correlation:** [Insert your takeaway—e.g., Higher production budgets showed a positive correlation with gross revenue, though mid-budget titles in specific genres achieved stronger percentage ROI / weak correlation with audience ratings].

## Business Recommendations
1. **Prioritize High-ROI Genre Allocation:** Weight production capital toward genres demonstrating consistent net profit margins rather than relying solely on high-budget tentpoles.
2. **Separate Revenue Strategy from Audience Reach:** Treat high-budget, broad-appeal genres as gross revenue drivers while leveraging lower-cost, high-engagement genres for steady margin efficiency.
