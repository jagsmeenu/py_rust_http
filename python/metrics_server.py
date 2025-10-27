#!/usr/bin/env python3
"""
Metrics server to expose Prometheus metrics from Rust library
Also generates internal traffic to populate metrics for Grafana
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import rust_http_parallel
from urllib.parse import urlparse, parse_qs
import threading
import time
import random

# Global client for metrics (shared by both HTTP server and traffic generator)
metrics_client = rust_http_parallel.HttpClient(30, 100)

class MetricsHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        """Suppress default logging"""
        pass
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/metrics':
            # Prometheus metrics endpoint
            try:
                metrics = metrics_client.get_metrics()
                self.send_response(200)
                self.send_header('Content-Type', 'text/plain; version=0.0.4')
                self.end_headers()
                self.wfile.write(metrics.encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'text/plain')
                self.end_headers()
                self.wfile.write(f"Error: {str(e)}".encode('utf-8'))
        
        elif parsed_path.path == '/health':
            # Health check
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'OK')
        
        else:
            self.send_response(404)
            self.end_headers()

def generate_traffic():
    """Background thread that generates HTTP traffic using the same client"""
    print("🚀 Internal traffic generator started")
    print("=" * 60)
    
    # Wait for backend to be ready
    time.sleep(5)
    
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
            
            # Execute parallel requests using the SAME client as metrics server
            start_time = time.time()
            results, metrics = metrics_client.execute_requests(
                endpoint=endpoint,
                method=method,
                requests=requests
            )
            
            duration_ms = (time.time() - start_time) * 1000
            successful = len([r for r in results if r and 'error' not in r.lower()])
            
            print(f"Traffic Batch {batch:4d}: {method:4s} | Requests: {successful:2d}/{num_requests:2d} | Time: {duration_ms:7.2f}ms")
            
        except Exception as e:
            print(f"Traffic Batch {batch}: Error - {e}")
            time.sleep(1)
        
        # Small delay between batches
        time.sleep(random.uniform(0.5, 2.0))

def run_server(port=9090):
    try:
        # Start traffic generator in background thread
        traffic_thread = threading.Thread(target=generate_traffic, daemon=True)
        traffic_thread.start()
        print("✅ Traffic generator thread started")
        
        server = HTTPServer(('0.0.0.0', port), MetricsHandler)
        print(f"📊 Metrics server running on port {port}")
        print(f"📈 Prometheus endpoint: http://localhost:{port}/metrics")
        print(f"❤️  Health check: http://localhost:{port}/health")
        print("=" * 60)
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down metrics server...")
    except Exception as e:
        print(f"Error starting metrics server: {e}")
        raise

if __name__ == '__main__':
    run_server()
