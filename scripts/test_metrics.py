#!/usr/bin/env python3
"""Test that metrics are being generated and exposed"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'python'))

from python.client import ParallelHttpClient

# Create client
client = ParallelHttpClient(timeout_secs=30, max_connections=100)

# Make some requests
print("Making test requests...")
requests = [
    ({}, {"user_id": f"{i}", "action": "test"})
    for i in range(10)
]

results, metrics = client.execute(
    endpoint="http://localhost:8000/get",
    method="GET",
    requests=requests
)

print(f"\n✅ Made {len(results)} requests")
print(f"⏱️  Time: {metrics.get('python_total_ms', 0):.2f}ms")

# Get Prometheus metrics
print("\n📊 Prometheus Metrics:")
print("=" * 60)
prometheus_metrics = client.get_prometheus_metrics()
print(prometheus_metrics)
