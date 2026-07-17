import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.etl_pipeline import ETLPipeline

print("Starting ETL Pipeline Test...")

# Create pipeline instance
pipeline = ETLPipeline()

# Generate sample data first
print("Generating sample data...")
from src.sample_data_generator import generate_sample_data
generate_sample_data()

# Run pipeline
print("Running ETL...")
summary = pipeline.run()

print("\nSUMMARY:")
for key, value in summary.items():
    print(f"   {key}: {value}")

print("\nDone!")