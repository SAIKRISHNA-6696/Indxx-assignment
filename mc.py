import pandas as pd
import yfinance as yf
import time

# Load your input CSV
input_file = "filtered_auto_ancillary_stocks.csv"   # change this
df = pd.read_csv(input_file)

# Ensure correct column names
# Assuming columns are: name, symbol
# df.columns = ["name", "symbol"]

market_caps = []

for sym in df["symbol"]:
    ticker = sym + ".NS"   # NSE format for Yahoo Finance
    
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        mcap = info.get("marketCap", None)
        
        market_caps.append(mcap)
        print(f"{sym}: {mcap}")
        
    except Exception as e:
        print(f"Error for {sym}: {e}")
        market_caps.append(None)
    
    time.sleep(0.5)  # avoid rate limit

# Add to dataframe
df["market_cap"] = market_caps

# Save output
output_file = "stocks_with_marketcap.csv"
df.to_csv(output_file, index=False)

print(f"\nSaved to {output_file}")