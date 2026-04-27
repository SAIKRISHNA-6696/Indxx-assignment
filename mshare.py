import requests
import pandas as pd

def get_shareholding(symbol):
    url = f"https://www.nseindia.com/api/corporates-share-holdings?symbol={symbol}"
    
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json",
        "Referer": "https://www.nseindia.com/"
    }

    session = requests.Session()
    session.get("https://www.nseindia.com", headers=headers)  # establish session
    
    response = session.get(url, headers=headers)
    
    if response.status_code != 200:
        return None
    
    data = response.json()
    
    try:
        latest = data["data"][0]["shareholdingPattern"]
        
        promoter = None
        public = None
        
        for item in latest:
            if item["category"] == "Promoter and Promoter Group":
                promoter = float(item["percentage"])
            elif item["category"] == "Public":
                public = float(item["percentage"])
        
        free_float = 100 - promoter if promoter is not None else None
        
        return {
            "symbol": symbol,
            "promoter_pct": promoter,
            "public_pct": public,
            "free_float_pct": free_float
        }
    
    except:
        return None


# Example
print(get_shareholding("TCS"))