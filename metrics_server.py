#!/usr/bin/env python3
"""
Metrics server to expose Prometheus metrics from Rust library
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import rust_http_parallel
from urllib.parse import urlparse, parse_qs

# Global client for metrics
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

def run_server(port=9090):
    server = HTTPServer(('0.0.0.0', port), MetricsHandler)
    print(f"Metrics server running on port {port}")
    print(f"Prometheus endpoint: http://localhost:{port}/metrics")
    server.serve_forever()

if __name__ == '__main__':
    run_server()
