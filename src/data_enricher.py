import pandas as pd
from pathlib import Path

class DataEnricher:
    """Combine sales data with external API data"""
    
    def __init__(self):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.raw_dir = self.base_dir / "data" / "raw"
        self.output_dir = self.base_dir / "data" / "output"
    
    def enrich_sales_with_weather(self, sales_df, weather_df):
        """Add weather data to sales by date"""
        
        # Ensure dates are in same format
        sales_df['Date'] = pd.to_datetime(sales_df['Order_Date']).dt.date
        weather_df['Date'] = pd.to_datetime(weather_df['Date']).dt.date
        
        # Merge on date
        enriched_df = sales_df.merge(weather_df, on='Date', how='left')
        
        # Save enriched data
        output_path = self.output_dir / "sales_with_weather.csv"
        enriched_df.to_csv(output_path, index=False)
        
        return enriched_df