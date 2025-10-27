#!/usr/bin/env python3
"""
Generate traffic to populate Grafana dashboard with metrics
"""
import time
import sys
import os

# Add python directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'python'))

try:
    from python.client import ParallelHttpClient
    
    print("🚀 Starting traffic generation...")
    print("This will generate HTTP requests to populate the Grafana dashboard\n")
    
    # Initialize client
    client = ParallelHttpClient(timeout_secs=30, max_connections=100)
    
    # Generate multiple batches of requests
    for batch in range(5):
        print(f"📤 Sending batch {batch + 1}/5...")
        
        # Prepare requests - mix of GET and POST
        if batch % 2 == 0:
            # GET requests
            requests = [
                ({}, {"user_id": f"{i}", "action": "view", "batch": str(batch)})
                for i in range(20)
            ]
            endpoint = "http://localhost:8000/get"
            method = "GET"
        else:
            # POST requests
            requests = [
                ({"user_id": f"{i}", "action": "submit", "batch": batch, "data": "test"}, {})
                for i in range(20)
            ]
            endpoint = "http://localhost:8000/post"
            method = "POST"
        
        try:
            # Execute parallel requests
            results, metrics = client.execute(
                endpoint=endpoint,
                method=method,
                requests=requests
            )
            
            successful = int(metrics.get('request_count', 0))
            total = len(requests)
            failed = total - successful
            duration = metrics.get('python_total_ms', 0)
            
            print(f"   ✅ Successful: {successful}")
            print(f"   ❌ Failed: {failed}")
            print(f"   ⏱️  Time: {duration:.2f}ms")
            print()
            
        except Exception as e:
            print(f"   ⚠️  Error: {e}")
            print()
        
        # Wait a bit between batches
        if batch < 4:
            time.sleep(2)
    
    print("✨ Traffic generation complete!")
    print(f"\n📊 Now open Grafana at: http://localhost:3000")
    print("   - Username: admin")
    print("   - Password: admin")
    print("\nYou should see metrics in the 'HTTP Parallel Client Metrics' dashboard!")
    
except ImportError as e:
    print(f"❌ Error: {e}")
    print("\n⚠️  It looks like the Rust extension is not built.")
    print("Please run: maturin develop --release")
    sys.exit(1)
