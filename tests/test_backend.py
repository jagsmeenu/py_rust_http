#!/usr/bin/env python3
"""
Integration tests for the backend server
Tests that the backend responds correctly to GET and POST requests
"""
import unittest
import requests
import json
import pytest


class TestBackendServer(unittest.TestCase):
    """Integration tests for backend server endpoints"""
    
    BASE_URL = "http://localhost:8080"
    
    @classmethod
    def setUpClass(cls):
        """Check if backend server is running before tests"""
        try:
            response = requests.get(f"{cls.BASE_URL}/health", timeout=2)
            if response.status_code != 200:
                raise ConnectionError("Backend server not healthy")
        except requests.exceptions.ConnectionError:
            pytest.skip("Backend server is not running on localhost:8080")
    
    def test_root_endpoint(self):
        """Test root endpoint returns success"""
        response = requests.get(f"{self.BASE_URL}/")
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("service", data)
        self.assertIn("version", data)
        self.assertIn("endpoints", data)
    
    def test_health_endpoint(self):
        """Test health check endpoint"""
        response = requests.get(f"{self.BASE_URL}/health")
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("status", data)
        self.assertEqual(data["status"], "healthy")
    
    def test_get_endpoint_with_params(self):
        """Test GET endpoint with query parameters"""
        params = {"user_id": "123", "action": "test"}
        response = requests.get(f"{self.BASE_URL}/get", params=params)
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["user_id"], "123")
        self.assertEqual(data["action"], "test")
    
    def test_get_endpoint_without_params(self):
        """Test GET endpoint without parameters"""
        response = requests.get(f"{self.BASE_URL}/get")
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, dict)
    
    def test_post_endpoint_with_json(self):
        """Test POST endpoint with JSON payload"""
        params = {"action": "create", "batch": "test"}
        payload = {
            "name": "Test User",
            "email": "test@example.com",
            "data": {"id": 1, "value": "test"}
        }
        
        response = requests.post(
            f"{self.BASE_URL}/post",
            params=params,
            json=payload
        )
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["action"], "create")
        self.assertIn("received_data", data)
        self.assertEqual(data["received_data"]["name"], "Test User")
        self.assertEqual(data["received_data"]["email"], "test@example.com")
    
    def test_post_endpoint_empty_payload(self):
        """Test POST endpoint with empty payload"""
        response = requests.post(f"{self.BASE_URL}/post", json={})
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("received_data", data)
    
    def test_response_headers(self):
        """Test that response includes proper headers"""
        response = requests.get(f"{self.BASE_URL}/health")
        
        self.assertEqual(response.status_code, 200)
        self.assertIn("content-type", response.headers)
        self.assertIn("application/json", response.headers["content-type"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
