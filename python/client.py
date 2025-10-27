#!/usr/bin/env python3
"""
Python client for the Rust HTTP parallel library with metrics
"""
import json
import time
import rust_http_parallel
from typing import List, Tuple, Dict, Any

class ParallelHttpClient:
    def __init__(self, timeout_secs=30, max_connections=100):
        """
        Initialize the HTTP client
        
        Args:
            timeout_secs: Request timeout in seconds
            max_connections: Maximum concurrent connections
        """
        self.client = rust_http_parallel.HttpClient(timeout_secs, max_connections)
        self.metrics = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'total_python_time_ms': 0.0,
            'batches': []
        }
    
    def execute(self, endpoint: str, method: str, requests: List[Tuple[Dict, Dict]]) -> Tuple[List[str], Dict[str, float]]:
        """
        Execute parallel HTTP requests with timing metrics
        
        Args:
            endpoint: REST API endpoint URL
            method: HTTP method ('GET' or 'POST')
            requests: List of tuples (payload_dict, query_params_dict)
                     - payload_dict: Dict to be sent as JSON (empty dict for GET)
                     - query_params_dict: Dict of query parameters
        
        Returns:
            Tuple of (List of response bodies, metrics dictionary)
        """
        if not requests:
            raise ValueError("requests list cannot be empty")
        
        python_start = time.perf_counter()
        
        # Convert payload dicts to JSON strings
        ser_start = time.perf_counter()
        formatted_requests = []
        for payload, query_params in requests:
            payload_str = json.dumps(payload) if payload else ""
            formatted_requests.append((payload_str, query_params))
        ser_duration = (time.perf_counter() - ser_start) * 1000.0
        
        # Execute requests and get Rust-side metrics
        rust_start = time.perf_counter()
        results, rust_metrics = self.client.execute_requests(endpoint, method, formatted_requests)
        rust_duration = (time.perf_counter() - rust_start) * 1000.0
        
        python_duration = (time.perf_counter() - python_start) * 1000.0
        
        # Combine metrics
        combined_metrics = {
            'python_total_ms': python_duration,
            'python_serialization_ms': ser_duration,
            'rust_total_ms': rust_duration,
            **rust_metrics
        }
        
        # Update overall metrics
        self.metrics['total_requests'] += len(requests)
        self.metrics['successful_requests'] += len(results)
        self.metrics['total_python_time_ms'] += python_duration
        self.metrics['batches'].append(combined_metrics)
        
        return results, combined_metrics
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get accumulated metrics"""
        return self.metrics
    
    def get_prometheus_metrics(self) -> str:
        """Get Prometheus metrics from Rust library"""
        return self.client.get_metrics()
    
    def print_metrics(self, batch_metrics: Dict[str, float] = None):
        """Pretty print metrics"""
        if batch_metrics:
            print("\n=== Batch Metrics ===")
            print(f"Python Total:        {batch_metrics['python_total_ms']:.2f} ms")
            print(f"  - Serialization:   {batch_metrics['python_serialization_ms']:.2f} ms")
            print(f"Rust Total:          {batch_metrics['rust_total_ms']:.2f} ms")
            print(f"  - Parse:           {batch_metrics['parse_duration_ms']:.2f} ms")
            print(f"  - Execution:       {batch_metrics['execution_duration_ms']:.2f} ms")
            print(f"  - Deserialization: {batch_metrics['deserialization_duration_ms']:.2f} ms")
            print(f"Total Duration:      {batch_metrics['total_duration_ms']:.2f} ms")
            print(f"Request Count:       {int(batch_metrics['request_count'])}")
            print(f"Avg per Request:     {batch_metrics['execution_duration_ms'] / batch_metrics['request_count']:.2f} ms")
        
        print("\n=== Overall Metrics ===")
        metrics = self.get_metrics()
        print(f"Total Requests:      {metrics['total_requests']}")
        print(f"Successful:          {metrics['successful_requests']}")
        print(f"Failed:              {metrics['failed_requests']}")
        print(f"Total Python Time:   {metrics['total_python_time_ms']:.2f} ms")
        print(f"Batches Executed:    {len(metrics['batches'])}")


# Example usage
if __name__ == "__main__":
    # Use localhost since nginx is in the same container
    client = ParallelHttpClient(timeout_secs=30, max_connections=50)
    
    # Example 1: GET requests with query parameters
    print("=== GET Example ===")
    get_requests = [
        ({}, {"user_id": str(i), "action": "fetch"})
        for i in range(1, 11)
    ]
    
    try:
        results, metrics = client.execute(
            endpoint="http://localhost:8000/api/get",
            method="GET",
            requests=get_requests
        )
        print(f"\nReceived {len(results)} responses")
        for i, result in enumerate(results[:3]):  # Show first 3
            print(f"Response {i+1}: {result[:100]}...")
        
        client.print_metrics(metrics)
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 2: POST requests with payloads and query parameters
    print("\n\n=== POST Example ===")
    post_requests = [
        (
            {"name": f"User {i}", "email": f"user{i}@example.com", "data": {"id": i}},
            {"action": "create", "batch": "test"}
        )
        for i in range(1, 21)
    ]
    
    try:
        results, metrics = client.execute(
            endpoint="http://localhost:8000/api/post",
            method="POST",
            requests=post_requests
        )
        print(f"\nReceived {len(results)} responses")
        for i, result in enumerate(results[:3]):  # Show first 3
            print(f"Response {i+1}: {result[:100]}...")
        
        client.print_metrics(metrics)
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Print Prometheus metrics
    print("\n\n=== Prometheus Metrics ===")
    print(client.get_prometheus_metrics())
