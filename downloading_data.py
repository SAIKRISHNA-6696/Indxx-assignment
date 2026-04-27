import pandas as pd
import yfinance as yf
import os
from datetime import datetime

# =========================
# CONFIG
# =========================
INPUT_FILE = "filtered_auto_ancillary_stocks.csv"   # your CSV
OUTPUT_FOLDER = "stock_data"
COMBINED_FILE = "combined_data.csv"
START_DATE = "2023-04-24"   # 3+ years
END_DATE = "2026-04-24"

# =========================
# SETUP
# =========================
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(INPUT_FILE)

# Clean column names (important)
df.columns = df.columns.str.strip().str.lower()

# Expect columns: symbol, name
if 'symbol' not in df.columns:
    raise ValueError("CSV must have 'symbol' column")

# Clean symbols
df['symbol'] = df['symbol'].astype(str).str.strip().str.upper()

# =========================
# DOWNLOAD FUNCTION
# =========================
all_data = []
failed_tickers = []

for _, row in df.iterrows():
    symbol = row['symbol']
    name = row.get('name', '')

    ticker = symbol + ".NS"

    print(f"\n📥 Downloading: {name} ({ticker})")

    try:
        data = yf.download(
            ticker,
            start=START_DATE,
            end=END_DATE,
            progress=False,
            auto_adjust=False
        )

        if data.empty:
            print(f"❌ No data for {ticker}")
            failed_tickers.append(symbol)
            continue

        # Add metadata
        data['symbol'] = symbol
        data['name'] = name

        # Save individual file
        file_path = os.path.join(OUTPUT_FOLDER, f"{symbol}.csv")
        data.to_csv(file_path)

        print(f"✅ Saved: {file_path}")

        all_data.append(data)

    except Exception as e:
        print(f"⚠️ Error for {ticker}: {e}")
        failed_tickers.append(symbol)

# =========================
# COMBINE ALL DATA
# =========================
if all_data:
    combined_df = pd.concat(all_data)
    combined_df.to_csv(COMBINED_FILE)
    print(f"\n📊 Combined data saved to {COMBINED_FILE}")

# =========================
# SAVE FAILED TICKERS
# =========================
if failed_tickers:
    failed_df = pd.DataFrame({'failed_symbol': failed_tickers})
    failed_df.to_csv("failed_tickers.csv", index=False)
    print("\n⚠️ Failed tickers saved to failed_tickers.csv")

# =========================
# SUMMARY
# =========================
print("\n=========================")
print(f"Total Stocks: {len(df)}")
print(f"Successful: {len(all_data)}")
print(f"Failed: {len(failed_tickers)}")
print("=========================")