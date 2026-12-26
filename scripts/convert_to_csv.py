import pandas as pd
from concurrent.futures import ProcessPoolExecutor

file = "data/raw/online_retail_II.xlsx"
sheets = ["Year 2009-2010", "Year 2010-2011"]


def read_sheet(sheet):
    return pd.read_excel(file, sheet_name=sheet, dtype={"Invoice": str, "StockCode": str})


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as pool:
        data = list(pool.map(read_sheet, sheets))

    for sheet, part in zip(sheets, data):
        print(sheet, part.shape)

    df = pd.concat(data)
    df.to_csv("data/raw/online_retail.csv", index=False)
    print("Total", df.shape)
