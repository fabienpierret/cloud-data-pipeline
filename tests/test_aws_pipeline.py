"""
Tests for AWS pipeline
"""

import pytest
from pathlib import Path
import tempfile
from src.aws_pipeline import AWSPipeline


class TestAWSPipeline:
    """Test cases for AWSPipeline"""
    
    def test_initialization(self):
        """Test pipeline initialization"""
        pipeline = AWSPipeline(
            bucket_name="test-bucket",
            region="us-east-1"
        )
        
        assert pipeline.bucket_name == "test-bucket"
        assert pipeline.region == "us-east-1"
    
    def test_extract_from_local(self):
        """Test extracting from local file"""
        pipeline = AWSPipeline(bucket_name="test-bucket")
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("test,data\n1,2\n3,4")
            temp_path = f.name
        
        try:
            data = pipeline.extract(temp_path)
            
            assert data is not None
            assert 'data' in data
            assert 'source' in data
            assert data['source'] == temp_path
        finally:
            Path(temp_path).unlink()
    
    def test_transform(self):
        """Test data transformation"""
        pipeline = AWSPipeline(bucket_name="test-bucket")
        
        input_data = {
            'data': b'test data',
            'source': 'test.csv',
            'size': 9
        }
        
        transformed = pipeline.transform(input_data)
        
        assert transformed is not None
        assert transformed['transformed'] is True
        assert transformed['source'] == input_data['source']


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

