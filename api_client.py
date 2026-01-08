import pandas as pd
import requests
from data_contract import validate_contract

class TimeSeriesAPIClient:
    def __init__(self, asset_id : str , currency:str = "usd" , days: int = 7):
        
        self.base_url = "https://api.coingecko.com/api/v3"
        self.asset_id = asset_id
        self.currency = currency
        self.days = days
        
    def _featch_raw_data(self):
        # API request logic

        url = (f"{self.base_url}/coins/{self.asset_id}/market_chart")

        params = {
            "vs_currency": self.currency,
            "days": self.days,
            "interval": "daily"
        }

        response = requests.get(url,params=params)

        if response.status_code != 200 :
            raise RuntimeError(
                f"API call failed: {response.status_code} - {response.text}"
            )
        
        return response.json()
    
    def _parse_response(self , data:dict):
        # JSON → normalized structure

        prices = data.get("prices")

        if not prices :
            raise RuntimeError(
                "No price data found in API response"
            )
        
        # Convert to DataFrame
        df = pd.DataFrame(prices , columns=['timestamps','price'] )
        
        # Convert timestamp from milliseconds to datetime
        df['timestamps'] = pd.to_datetime(df['timestamps'],unit = 'ms')
        
        # Ensure price is float
        df["price"] = df['price'].astype(float)

        return df 
    
    def get_time_series(self):

        data = self._featch_raw_data()
    
        df = self._parse_response(data=data)
    
        df = validate_contract(df=df) # enforce data contract

        return df

