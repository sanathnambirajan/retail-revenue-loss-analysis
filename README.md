# Retail Revenue Loss Analysis

This project looks at where a UK online retailer loses revenue through cancelled orders and customers who stop buying.

**Status:** Day 1 of 3 completed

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

Python (Pandas, Matplotlib), SQL and Power BI

## Day 1 findings

- 1 to 9 December 2010 is in both Excel sheets, so these sales are counted twice in the raw data.
- 22.8% of rows have no customer ID.
- 19,494 rows are cancellations.
- Some rows are fees, postage or manual entries and not real products.
- Sales are highest in November in both years.

![Monthly sales](images/monthly_sales.png)

These numbers are from the first look and can change after cleaning.

## How to run

1. Download the dataset and put `online_retail_II.xlsx` in `data/raw`
2. Run these commands from the project folder

```
pip install -r requirements.txt
python scripts/convert_to_csv.py
```

3. Open `notebooks/01_data_understanding.ipynb`

## Progress

See [PROGRESS.md](PROGRESS.md)
