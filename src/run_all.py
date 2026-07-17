# run_all.py - Simplified Working Version
from etl_pipeline import ETLPipeline

def run_full_pipeline():
    print("Running full data pipeline...")
    print("=" * 50)
    
    # Run ETL pipeline
    print("\nRunning ETL pipeline...")
    pipeline = ETLPipeline()
    
    # Check for CSV files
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
    print("Full pipeline complete!")
    print("\nSummary:")
    for key, value in summary.items():
        print(f"   {key}: {value}")

if __name__ == "__main__":
    run_full_pipeline()