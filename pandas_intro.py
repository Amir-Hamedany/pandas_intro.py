import pandas as pd
import numpy as np

s = pd.Series([1, 3, 5, np.nan, 6, 8])
print("Series s:")
print(s)

df_from_series = pd.DataFrame(s)
print("\nDataFrame from Series:")
print(df_from_series)

dates = pd.date_range("20130101", periods=6)
print("\nDates:")
print(dates)

df = pd.DataFrame(np.random.randn(6, 4), index=dates, columns=list("ABCD"))
print("\nDataFrame df:")
print(df)

print("\nFirst 5 rows (df.head()):")
print(df.head())