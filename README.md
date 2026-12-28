# Retail Revenue Loss Analysis

This project looks at where a UK online retailer loses revenue through cancelled orders and customers who stop buying.

**Status:** Day 2 of 3 completed

## Business problem

The company sells gifts online, and many of its customers are wholesalers. Total sales look good, but some of the money is lost when orders are cancelled or customers do not come back. The goal is to find where this happens and what the company can do about it.

## Business questions

1. How much revenue is lost through cancellations?
2. Which products and countries have the most cancellations?
3. How do sales change during the year?
4. Which valuable customers have stopped buying?
5. How much of the revenue comes from repeat customers?

## Dataset

[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) from the UCI Machine Learning Repository (Chen, D., 2012, CC BY 4.0).

- 1,067,371 rows and 8 columns
- December 2009 to December 2011

The data file is too large for this repository, so it has to be downloaded from the link above.

## Tools

Python (Pandas, Matplotlib), SQL (SQLite) and Power BI

## Day 1 findings

- 1 to 9 December 2010 is in both Excel sheets, so these sales are counted twice in the raw data.
- 22.8% of rows have no customer ID.
- 19,494 rows are cancellations.
- Some rows are fees, postage or manual entries and not real products.
- Sales are highest in November in both years.

![Monthly sales](images/monthly_sales.png)

These numbers are from the first look, before cleaning.

## Data cleaning

- Removed 34,335 duplicate rows
- Removed rows with a zero or negative price
- Removed postage, fees, manual entries and other codes that are not normal products
- Removed one order of 38,970 GBP with a wrong price, which was reversed 3 minutes later

After cleaning there are 1,021,127 rows.

## Day 2 findings

- 3.65% of sales value was cancelled (716,426 GBP).
- Two very large orders make up about one third of this. Both were cancelled within 16 minutes and look like typing mistakes. Without them the rate is 2.43%.
- The Regency Cakestand has the highest cancelled value (16,545 GBP), but its cancellation rate is only 5%.
- Spain has the highest cancellation rate (13.3%), but almost all of it comes from one customer.
- Repeat customers bring in 96.7% of the revenue from customers with an ID.

![Cancellations by country](images/cancelled_by_country.png)

![Most cancelled products](images/cancelled_products.png)

## How to run

1. Download the dataset and put `online_retail_II.xlsx` in `data/raw`
2. Run these commands from the project folder

```
pip install -r requirements.txt
python scripts/convert_to_csv.py
python scripts/clean_data.py
```

3. Open the notebooks in the `notebooks` folder. The SQL queries are in the `sql` folder.

## Progress

See [PROGRESS.md](PROGRESS.md)
