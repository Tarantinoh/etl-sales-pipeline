import pandas as pd
import os
from pathlib import Path
from sqlalchemy import create_engine
from dotenv import load_dotenv
import logging
from datetime import datetime

# Import email sender
from email_sender import send_etl_report

# Load environment variables
load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ETLPipeline:
    """Extract, Transform, Load pipeline for sales data"""
    
    def __init__(self):
        """Initialize the ETL pipeline with database connection and paths"""
        self.raw_data = None
        self.processed_data = None
        self.db_engine = None
        
        # Database connection (MySQL)
        db_user = os.getenv("DB_USER", "root")
        db_password = os.getenv("DB_PASSWORD", "your_password")
        db_host = os.getenv("DB_HOST", "localhost")
        db_port = os.getenv("DB_PORT", "3306")
        db_name = os.getenv("DB_NAME", "sales_data")
        
        # MySQL connection string
        self.db_url = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
        self.db_engine = create_engine(self.db_url)
        
        # File paths
        self.base_dir = Path(__file__).resolve().parent.parent
        self.raw_dir = self.base_dir / "data" / "raw"
        self.processed_dir = self.base_dir / "data" / "processed"
        self.output_dir = self.base_dir / "data" / "output"
        
        # Create directories if they don't exist
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info("ETL Pipeline initialized")
    
    def extract(self, source_path=None):
        """Extract data from CSV or database"""
        logger.info("Extracting data...")
        
        if source_path:
            # Load from CSV
            self.raw_data = pd.read_csv(source_path)
            logger.info(f"Extracted {len(self.raw_data)} rows from {source_path}")
        else:
            # Try to find CSV in raw directory
            csv_files = list(self.raw_dir.glob("*.csv"))
            if csv_files:
                self.raw_data = pd.read_csv(csv_files[0])
                logger.info(f"Extracted {len(self.raw_data)} rows from {csv_files[0].name}")
            else:
                raise FileNotFoundError("No CSV file found in data/raw/")
        
        return self.raw_data
    
    def transform(self):
        """Clean and transform data"""
        logger.info("Transforming data...")
        
        df = self.raw_data.copy()
        
        # 1. Handle missing values
        df = df.dropna(subset=['Sales', 'Profit'])
        
        # 2. Convert date columns
        if 'Order_Date' in df.columns:
            df['Order_Date'] = pd.to_datetime(df['Order_Date'])
            df['Year'] = df['Order_Date'].dt.year
            df['Month'] = df['Order_Date'].dt.month
            df['Quarter'] = df['Order_Date'].dt.quarter
        
        # 3. Calculate derived columns
        if 'Sales' in df.columns and 'Profit' in df.columns:
            df['Profit_Margin'] = (df['Profit'] / df['Sales']) * 100
        
        # 4. Flag high value orders (top 25%)
        if 'Sales' in df.columns:
            df['High_Value'] = df['Sales'] > df['Sales'].quantile(0.75)
        
        # 5. Flag loss orders
        if 'Profit' in df.columns:
            df['Loss'] = df['Profit'] < 0
        
        # 6. Clean column names
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        
        self.processed_data = df
        logger.info(f"Transformed {len(self.processed_data)} rows")
        return self.processed_data
    
    def load(self):
        """Load processed data to MySQL and export as CSV"""
        logger.info("Loading data to MySQL...")
        
        # Load to MySQL
        self.processed_data.to_sql(
            'sales_data_clean',
            self.db_engine,
            if_exists='replace',
            index=False,
            chunksize=1000
        )
        logger.info(f"Loaded {len(self.processed_data)} rows to MySQL")
        
        # Export to CSV for Power BI
        csv_path = self.output_dir / "sales_data_clean.csv"
        self.processed_data.to_csv(csv_path, index=False)
        logger.info(f"CSV exported to: {csv_path}")
        
        return csv_path
    
    def generate_summary(self):
        """Generate summary statistics"""
        df = self.processed_data
        
        summary = {
            "Total Orders": len(df),
            "Total Sales": round(df['Sales'].sum(), 2),
            "Total Profit": round(df['Profit'].sum(), 2),
            "Average Profit Margin": round(df['Profit_Margin'].mean(), 2) if 'Profit_Margin' in df.columns else 0,
            "Unique Categories": df['Category'].nunique() if 'Category' in df.columns else 0,
            "High Value Orders": df['High_Value'].sum() if 'High_Value' in df.columns else 0,
            "Loss Orders": df['Loss'].sum() if 'Loss' in df.columns else 0,
        }
        
        # Save summary to file
        with open(self.output_dir / "summary_report.txt", "w") as f:
            f.write("=" * 50 + "\n")
            f.write("SALES DATA SUMMARY REPORT\n")
            f.write("=" * 50 + "\n\n")
            for key, value in summary.items():
                if isinstance(value, float):
                    f.write(f"{key}: ${value:,.2f}\n")
                else:
                    f.write(f"{key}: {value:,}\n")
        
        return summary
    
    def run(self, source_path=None):
        """Run the full ETL pipeline"""
        logger.info("Starting ETL Pipeline...")
        
        try:
            self.extract(source_path)
            self.transform()
            self.load()
            summary = self.generate_summary()
            
            # Send email report
            logger.info("Sending email report...")
            attachments = [
                self.output_dir / "sales_data_clean.csv",
                self.output_dir / "summary_report.txt"
            ]
            send_etl_report(summary, attachments)
            
            logger.info("ETL Pipeline completed successfully!")
            return summary
            
        except Exception as e:
            logger.error(f"ETL Pipeline failed: {e}")
            raise


# ====== MAIN EXECUTION ======
if __name__ == "__main__":
    print("Starting ETL Pipeline...")
    print("=" * 50)
    
    pipeline = ETLPipeline()
    
    # Check for CSV in raw directory
    csv_files = list(pipeline.raw_dir.glob("*.csv"))
    
    if csv_files:
        print(f"Found: {csv_files[0].name}")
        summary = pipeline.run(source_path=csv_files[0])
    else:
        print("No CSV found. Generating sample data...")
        from sample_data_generator import generate_sample_data
        generate_sample_data()
        summary = pipeline.run()
    
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    for key, value in summary.items():
        print(f"   {key}: {value}")
    
    print("\nETL Pipeline Complete!")
    print(f"CSV saved in: {pipeline.output_dir / 'sales_data_clean.csv'}")