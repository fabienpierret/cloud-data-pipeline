"""
GCP Pipeline Example
"""

from src.gcp_pipeline import GCPPipeline


def example_gcp_pipeline():
    """Example: GCP data pipeline"""
    print("=== GCP Data Pipeline Example ===")
    
    # Initialize pipeline
    pipeline = GCPPipeline(
        project_id="my-gcp-project",
        dataset_id="data_pipeline"
    )
    
    # Extract data
    print("Extracting data...")
    data = pipeline.extract(source="data/sample.csv")
    print(f"Extracted {data['size']} bytes from {data['source']}")
    
    # Transform
    print("Transforming data...")
    transformed = pipeline.transform(data)
    print(f"Transformed: {transformed['transformed']}")
    
    # Load to BigQuery
    print("Loading to BigQuery...")
    success = pipeline.load(transformed, table="processed_data")
    print(f"Load successful: {success}")


if __name__ == '__main__':
    example_gcp_pipeline()
    print("✅ GCP pipeline example completed!")

