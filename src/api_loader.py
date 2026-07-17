import requests
import pandas as pd
from datetime import datetime, timedelta
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

class APILoader:
    """Load data from external APIs and save as CSV"""
    
    def __init__(self):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.raw_dir = self.base_dir / "data" / "raw"
        self.raw_dir.mkdir(parents=True, exist_ok=True)
    
    def fetch_weather_data(self, city="Kampala", days=30):
        """Fetch weather data from OpenWeather API"""
        
        # Free API key (sign up at openweathermap.org)
        api_key = os.getenv("WEATHER_API_KEY", "your_api_key_here")
        url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            # Extract daily weather
            weather_list = []
            for item in data['list']:
                weather_list.append({
                    'Date': item['dt_txt'].split()[0],
                    'Temperature': item['main']['temp'],
                    'Rainfall': item.get('rain', {}).get('3h', 0),
                    'Humidity': item['main']['humidity'],
                    'Weather': item['weather'][0]['description']
                })
            
            df = pd.DataFrame(weather_list)
            df = df.drop_duplicates(subset=['Date'])
            
            # Save to raw folder
            output_path = self.raw_dir / "weather_data.csv"
            df.to_csv(output_path, index=False)
            logger.info(f"✅ Weather data saved to {output_path}")
            return df
            
        except Exception as e:
            logger.error(f"❌ Failed to fetch weather data: {e}")
            return None
    
    def fetch_exchange_rates(self, base_currency="USD"):
        """Fetch exchange rates from a free API"""
        
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            # Convert to DataFrame
            rates = data['rates']
            df = pd.DataFrame(list(rates.items()), columns=['Currency', 'Rate'])
            df['Base'] = base_currency
            df['Date'] = datetime.now().strftime('%Y-%m-%d')
            
            # Save to raw folder
            output_path = self.raw_dir / "exchange_rates.csv"
            df.to_csv(output_path, index=False)
            logger.info(f"✅ Exchange rates saved to {output_path}")
            return df
            
        except Exception as e:
            logger.error(f"❌ Failed to fetch exchange rates: {e}")
            return None


if __name__ == "__main__":
    loader = APILoader()
    
    # Test weather API
    print("🌤️ Fetching weather data...")
    loader.fetch_weather_data("Kampala")
    
    # Test exchange rates
    print("💰 Fetching exchange rates...")
    loader.fetch_exchange_rates("USD")