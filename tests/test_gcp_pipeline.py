"""
Tests for GCP pipeline
"""

import pytest
from pathlib import Path
import tempfile
from src.gcp_pipeline import GCPPipeline


class TestGCPPipeline:
    """Test cases for GCPPipeline"""
    
    def test_initialization(self):
        """Test pipeline initialization"""
        pipeline = GCPPipeline(
            project_id="test-project",
            dataset_id="test_dataset"
        )
        
        assert pipeline.project_id == "test-project"
        assert pipeline.dataset_id == "test_dataset"
    
    def test_extract_from_local(self):
        """Test extracting from local file"""
        pipeline = GCPPipeline(
            project_id="test-project",
            dataset_id="test_dataset"
        )
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("test,data\n1,2\n3,4")
            temp_path = f.name
        
        try:
            data = pipeline.extract(temp_path)
            
            assert data is not None
            assert 'data' in data
            assert 'source' in data
        finally:
            Path(temp_path).unlink()
    
    def test_transform(self):
        """Test data transformation"""
        pipeline = GCPPipeline(
            project_id="test-project",
            dataset_id="test_dataset"
        )
        
        input_data = {
            'data': b'test data',
            'source': 'test.csv',
            'size': 9
        }
        
        transformed = pipeline.transform(input_data)
        
        assert transformed is not None
        assert transformed['transformed'] is True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

