"""
AWS Pipeline Example
"""

from src.aws_pipeline import AWSPipeline


def example_aws_pipeline():
    """Example: AWS data pipeline"""
    print("=== AWS Data Pipeline Example ===")
    
    # Initialize pipeline
    pipeline = AWSPipeline(
        bucket_name="my-data-bucket",
        region="us-east-1"
    )
    
    # Extract data
    print("Extracting data...")
    data = pipeline.extract(source="data/sample.csv")
    print(f"Extracted {data['size']} bytes from {data['source']}")
    
    # Transform
    print("Transforming data...")
    transformed = pipeline.transform(data)
    print(f"Transformed: {transformed['transformed']}")
    
    # Load to S3
    print("Loading to S3...")
    success = pipeline.load(
        transformed,
        destination="s3://my-data-bucket/processed/data.csv"
    )
    print(f"Load successful: {success}")


if __name__ == '__main__':
    example_aws_pipeline()
    print("✅ AWS pipeline example completed!")

