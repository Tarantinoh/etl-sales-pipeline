import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path


def generate_sample_data():
    """Generate sample sales data if no dataset is available"""
    
    # Categories
    categories = ['Technology', 'Furniture', 'Office Supplies']
    sub_categories = {
        'Technology': ['Phones', 'Accessories', 'Computers'],
        'Furniture': ['Chairs', 'Tables', 'Storage'],
        'Office Supplies': ['Paper', 'Pens', 'Binders']
    }
    
    # Regions
    regions = ['East', 'West', 'North', 'South']
    
    # Generate 5000 rows
    data = []
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range = (end_date - start_date).days
    
    for i in range(5000):
        category = random.choice(categories)
        sub_category = random.choice(sub_categories[category])
        
        order_date = start_date + timedelta(days=random.randint(0, date_range))
        sales = round(random.uniform(10, 5000), 2)
        profit = round(sales * random.uniform(0.01, 0.4), 2)
        quantity = random.randint(1, 10)
        
        data.append({
            'Order_ID': f'ORD-{i+1:05d}',
            'Order_Date': order_date,
            'Region': random.choice(regions),
            'Category': category,
            'Sub_Category': sub_category,
            'Sales': sales,
            'Profit': profit,
            'Quantity': quantity,
            'Customer': f'Customer_{random.randint(1, 1000)}'
        })
    
    df = pd.DataFrame(data)
    
    # Save to raw directory
    raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    output_path = raw_dir / "superstore_sales.csv"
    df.to_csv(output_path, index=False)
    
    print(f" Generated {len(df)} rows of sample data at: {output_path}")
    return output_path


if __name__ == "__main__":
    generate_sample_data()