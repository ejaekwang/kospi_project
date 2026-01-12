from pykrx import stock
import pandas as pd
import matplotlib.pyplot as plt

start_date = "20251001"
end_date = "20260109"

# KOSPI 지수 (1001)
df = stock.get_index_ohlcv(start_date, end_date, "1001")
df.reset_index(inplace=True)

plt.figure(figsize=(10, 5))
plt.plot(df['날짜'], df['종가'], linestyle='--')
plt.title("KOSPI Index (2025-11-01 ~ 2026-01-09)")
plt.xlabel("Date")
plt.ylabel("Index")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
