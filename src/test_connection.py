import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

db_user = os.getenv("DB_USER", "root")
db_password = os.getenv("DB_PASSWORD", "your_password")
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "3306")
db_name = os.getenv("DB_NAME", "sales_data")

db_url = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

print(f"Connecting with: mysql+pymysql://{db_user}:***@{db_host}:{db_port}/{db_name}")

try:
    engine = create_engine(db_url)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT VERSION()"))
        version = result.fetchone()[0]
        print(f"Connection successful! MySQL Version: {version}")
        
        # Also check if sales_data_clean exists
        result = conn.execute(text("SHOW TABLES FROM sales_data"))
        tables = result.fetchall()
        print(f"Tables in sales_data: {[t[0] for t in tables]}")
        
except Exception as e:
    print(f"❌ Connection failed: {e}")