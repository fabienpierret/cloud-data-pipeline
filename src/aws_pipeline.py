"""
AWS Data Pipeline - Cloud ETL on AWS
"""

from typing import Dict, Any, Optional
import os
import boto3
from botocore.exceptions import ClientError


class AWSPipeline:
    """AWS-based data pipeline"""
    
    def __init__(
        self,
        bucket_name: str,
        region: str = "us-east-1",
        aws_access_key_id: Optional[str] = None,
        aws_secret_access_key: Optional[str] = None
    ):
        """
        Initialize AWS pipeline
        
        Args:
            bucket_name: S3 bucket name
            region: AWS region
            aws_access_key_id: AWS access key (optional, uses env vars)
            aws_secret_access_key: AWS secret key (optional, uses env vars)
        """
        self.bucket_name = bucket_name
        self.region = region
        
        # Initialize S3 client
        self.s3_client = boto3.client(
            's3',
            region_name=region,
            aws_access_key_id=aws_access_key_id or os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=aws_secret_access_key or os.getenv('AWS_SECRET_ACCESS_KEY')
        )
        
        # Initialize Lambda client
        self.lambda_client = boto3.client(
            'lambda',
            region_name=region,
            aws_access_key_id=aws_access_key_id or os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=aws_secret_access_key or os.getenv('AWS_SECRET_ACCESS_KEY')
        )
    
    def extract(self, source: str) -> Dict[str, Any]:
        """
        Extract data from source
        
        Args:
            source: Source path (S3 URI or local file)
            
        Returns:
            Dictionary with extracted data
        """
        if source.startswith('s3://'):
            # Extract from S3
            return self._extract_from_s3(source)
        else:
            # Extract from local file
            return self._extract_from_local(source)
    
    def _extract_from_s3(self, s3_uri: str) -> Dict[str, Any]:
        """Extract data from S3"""
        # Parse S3 URI
        bucket, key = s3_uri.replace('s3://', '').split('/', 1)
        
        try:
            response = self.s3_client.get_object(Bucket=bucket, Key=key)
            data = response['Body'].read()
            
            return {
                'data': data,
                'source': s3_uri,
                'size': len(data)
            }
        except ClientError as e:
            raise ValueError(f"Error extracting from S3: {str(e)}")
    
    def _extract_from_local(self, file_path: str) -> Dict[str, Any]:
        """Extract data from local file"""
        from pathlib import Path
        
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        data = path.read_bytes()
        
        return {
            'data': data,
            'source': file_path,
            'size': len(data)
        }
    
    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transform data
        
        Args:
            data: Input data dictionary
            
        Returns:
            Transformed data dictionary
        """
        # Placeholder transformation
        # In production, would apply actual transformations
        transformed_data = {
            'data': data['data'],
            'transformed': True,
            'source': data['source']
        }
        
        return transformed_data
    
    def load(self, data: Dict[str, Any], destination: str) -> bool:
        """
        Load data to destination
        
        Args:
            data: Data to load
            destination: Destination path (S3 URI)
            
        Returns:
            True if successful
        """
        if not destination.startswith('s3://'):
            raise ValueError("Destination must be S3 URI (s3://bucket/key)")
        
        # Parse S3 URI
        bucket, key = destination.replace('s3://', '').split('/', 1)
        
        try:
            self.s3_client.put_object(
                Bucket=bucket,
                Key=key,
                Body=data['data']
            )
            return True
        except ClientError as e:
            raise ValueError(f"Error loading to S3: {str(e)}")
    
    def run_lambda_function(
        self,
        function_name: str,
        payload: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Invoke Lambda function for processing
        
        Args:
            function_name: Lambda function name
            payload: Function payload
            
        Returns:
            Function response
        """
        import json
        
        try:
            response = self.lambda_client.invoke(
                FunctionName=function_name,
                InvocationType='RequestResponse',
                Payload=json.dumps(payload)
            )
            
            result = json.loads(response['Payload'].read())
            return result
        except ClientError as e:
            raise ValueError(f"Error invoking Lambda: {str(e)}")


def create_aws_pipeline(
    bucket_name: str,
    region: str = "us-east-1"
) -> AWSPipeline:
    """
    Convenience function to create AWS pipeline
    
    Args:
        bucket_name: S3 bucket name
        region: AWS region
        
    Returns:
        AWSPipeline instance
    """
    return AWSPipeline(bucket_name, region)

