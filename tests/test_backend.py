#!/usr/bin/env python3
"""
Quick test script for the backend server
Tests that the backend responds correctly to GET and POST requests
"""
import requests
import json

def test_backend(base_url="http://localhost:8080"):
    """Test the backend server endpoints"""
    
    print("=" * 60)
    print("Testing Backend Server")
    print(f"Base URL: {base_url}")
    print("=" * 60)
    
    # Test root endpoint
    print("\n1. Testing root endpoint (/)...")
    try:
        response = requests.get(f"{base_url}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        assert response.status_code == 200, "Root endpoint failed"
        print("   ✓ Root endpoint working")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test health endpoint
    print("\n2. Testing health endpoint (/health)...")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        assert response.status_code == 200, "Health endpoint failed"
        print("   ✓ Health endpoint working")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test GET endpoint
    print("\n3. Testing GET endpoint (/get)...")
    try:
        params = {"user_id": "123", "action": "test"}
        response = requests.get(f"{base_url}/get", params=params)
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Response: {json.dumps(data, indent=2)}")
        assert response.status_code == 200, "GET endpoint failed"
        assert data['user_id'] == "123", "User ID mismatch"
        assert data['action'] == "test", "Action mismatch"
        print("   ✓ GET endpoint working")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test POST endpoint
    print("\n4. Testing POST endpoint (/post)...")
    try:
        params = {"action": "create", "batch": "test"}
        payload = {
            "name": "Test User",
            "email": "test@example.com",
            "data": {"id": 1, "value": "test"}
        }
        response = requests.post(
            f"{base_url}/post",
            params=params,
            json=payload
        )
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Response: {json.dumps(data, indent=2)}")
        assert response.status_code == 200, "POST endpoint failed"
        assert data['action'] == "create", "Action mismatch"
        assert data['received_data']['name'] == "Test User", "Payload mismatch"
        print("   ✓ POST endpoint working")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("✓ All backend tests passed!")
    print("=" * 60)
    return True


if __name__ == "__main__":
    import sys
    
    # Check if backend is running
    try:
        response = requests.get("http://localhost:8080/health", timeout=2)
        test_backend()
    except requests.exceptions.ConnectionError:
        print("\n❌ Backend server is not running!")
        print("\nTo start the backend server, run:")
        print("  python backend_server.py")
        print("\nOr if using Docker:")
        print("  start-container.bat")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error connecting to backend: {e}")
        sys.exit(1)
