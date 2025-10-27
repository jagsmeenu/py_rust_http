#!/usr/bin/env python3
"""
Internal traffic generator that runs inside the Docker container.
This generates HTTP requests using the Rust client and updates metrics
that are exposed via the metrics server on port 9090.
"""
import time
import random
import sys
import os

# Import the Rust HTTP client
import rust_http_parallel

def generate_traffic():
    """Generate continuous HTTP traffic to populate metrics"""
    print("🚀 Internal Traffic Generator Started")
    print("📊 Generating metrics for Grafana dashboard...")
    print("=" * 60)
    
    # Create the HTTP client - this shares global metrics with metrics_server.py
    client = rust_http_parallel.HttpClient(timeout_secs=30, max_connections=100)
    
    batch = 0
    
    while True:
        try:
            batch += 1
            
            # Randomly choose GET or POST
            if random.choice([True, False]):
                # GET requests with varying load
                num_requests = random.randint(10, 50)
                requests = []
                
                for i in range(num_requests):
                    payload = ""  # Empty for GET
                    params = {
                        "user_id": str(i),
                        "action": "view",
                        "batch": str(batch)
                    }
                    requests.append((payload, params))
                
                endpoint = "http://localhost:8080/get"
                method = "GET"
            else:
                # POST requests
                num_requests = random.randint(10, 50)
                requests = []
                
                for i in range(num_requests):
                    payload = f'{{"user_id": "{i}", "action": "submit", "batch": {batch}, "data": "item_{i}"}}'
                    params = {}
                    requests.append((payload, params))
                
                endpoint = "http://localhost:8080/post"
                method = "POST"
            
            # Execute parallel requests
            start_time = time.time()
            results, metrics = client.execute_requests(
                endpoint=endpoint,
                method=method,
                requests=requests
            )
            
            duration_ms = (time.time() - start_time) * 1000
            successful = len([r for r in results if r and 'error' not in r.lower()])
            
            print(f"Batch {batch:4d}: {method:4s} | Requests: {successful:2d}/{num_requests:2d} | Time: {duration_ms:7.2f}ms")
            
        except Exception as e:
            print(f"Batch {batch}: Error - {e}")
            time.sleep(1)  # Wait a bit on error
        
        # Small delay between batches
        time.sleep(random.uniform(0.5, 2.0))


if __name__ == '__main__':
    try:
        # Small initial delay to ensure backend server is up
        print("⏳ Waiting for backend server to be ready...")
        time.sleep(5)
        generate_traffic()
    except KeyboardInterrupt:
        print("\n✨ Traffic generator stopped")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)
