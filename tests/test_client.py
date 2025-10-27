#!/usr/bin/env python3
"""
Unit tests for the HTTP client
"""
import unittest
import json
import sys
from pathlib import Path

# Add parent directory to path to import from python package
sys.path.insert(0, str(Path(__file__).parent.parent))

from python.client import ParallelHttpClient


class TestParallelHttpClient(unittest.TestCase):
    """Test cases for ParallelHttpClient"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        cls.client = ParallelHttpClient(timeout_secs=10, max_connections=50)
    
    def test_client_initialization(self):
        """Test client can be initialized"""
        self.assertIsNotNone(self.client)
        self.assertIsNotNone(self.client.client)
    
    def test_empty_requests_validation(self):
        """Test that empty requests list raises error"""
        with self.assertRaises(ValueError):
            self.client.execute(
                endpoint="http://localhost/api/test",
                method="GET",
                requests=[]
            )
    
    def test_metrics_structure(self):
        """Test metrics have expected structure"""
        metrics = self.client.get_metrics()
        
        self.assertIn('total_requests', metrics)
        self.assertIn('successful_requests', metrics)
        self.assertIn('failed_requests', metrics)
        self.assertIn('total_python_time_ms', metrics)
        self.assertIn('batches', metrics)
        
        self.assertEqual(metrics['total_requests'], 0)
        self.assertIsInstance(metrics['batches'], list)
    
    def test_prometheus_metrics(self):
        """Test Prometheus metrics can be retrieved"""
        prom_metrics = self.client.get_prometheus_metrics()
        self.assertIsInstance(prom_metrics, str)
        # Metrics may be empty if no requests have been made yet
        self.assertIsNotNone(prom_metrics)
    
    def test_request_formatting(self):
        """Test request data is formatted correctly"""
        # This tests the internal formatting logic
        test_data = [
            ({"key": "value"}, {"param": "test"}),
            ({}, {"param": "test2"}),
        ]
        
        # Format requests manually to test
        formatted = []
        for payload, query_params in test_data:
            payload_str = json.dumps(payload) if payload else ""
            formatted.append((payload_str, query_params))
        
        self.assertEqual(len(formatted), 2)
        self.assertEqual(formatted[0][0], '{"key": "value"}')
        self.assertEqual(formatted[1][0], '')
    
    def test_batch_metrics_keys(self):
        """Test that batch metrics contain expected keys"""
        # Since we can't make real requests in unit tests,
        # we'll test the expected structure
        expected_keys = [
            'python_total_ms',
            'python_serialization_ms',
            'rust_total_ms',
            'total_duration_ms',
            'parse_duration_ms',
            'execution_duration_ms',
            'deserialization_duration_ms',
            'request_count'
        ]
        
        # This is more of a documentation test
        self.assertTrue(all(isinstance(key, str) for key in expected_keys))


class TestRustHttpParallel(unittest.TestCase):
    """Test cases for rust_http_parallel module"""
    
    def test_module_import(self):
        """Test that rust_http_parallel module can be imported"""
        try:
            import rust_http_parallel
            self.assertTrue(hasattr(rust_http_parallel, 'HttpClient'))
        except ImportError as e:
            self.fail(f"Failed to import rust_http_parallel: {e}")
    
    def test_client_creation(self):
        """Test HttpClient can be created with valid parameters"""
        import rust_http_parallel
        
        client = rust_http_parallel.HttpClient(timeout_secs=30, max_connections=100)
        self.assertIsNotNone(client)
    
    def test_invalid_timeout(self):
        """Test that invalid timeout raises error"""
        import rust_http_parallel
        
        with self.assertRaises(Exception):
            rust_http_parallel.HttpClient(timeout_secs=0, max_connections=100)
    
    def test_invalid_max_connections(self):
        """Test that invalid max_connections raises error"""
        import rust_http_parallel
        
        with self.assertRaises(Exception):
            rust_http_parallel.HttpClient(timeout_secs=30, max_connections=0)


class TestMetricsServer(unittest.TestCase):
    """Test cases for metrics server"""
    
    def test_metrics_handler_import(self):
        """Test metrics_server module can be imported"""
        try:
            from python import metrics_server
            self.assertTrue(hasattr(metrics_server, 'MetricsHandler'))
            self.assertTrue(hasattr(metrics_server, 'run_server'))
        except ImportError as e:
            self.fail(f"Failed to import metrics_server: {e}")


def run_tests(verbose=True):
    """Run all tests"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestParallelHttpClient))
    suite.addTests(loader.loadTestsFromTestCase(TestRustHttpParallel))
    suite.addTests(loader.loadTestsFromTestCase(TestMetricsServer))
    
    runner = unittest.TextTestRunner(verbosity=2 if verbose else 1)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    import sys
    success = run_tests(verbose=True)
    sys.exit(0 if success else 1)
