#!/usr/bin/env python3
"""
Comprehensive benchmark script with detailed metrics
"""
import time
import json
from typing import List, Dict
import rust_http_parallel

class Benchmark:
    def __init__(self, client: rust_http_parallel.HttpClient):
        self.client = client
        self.results = []
    
    def run_benchmark(self, name: str, endpoint: str, method: str, 
                     num_requests: int, payload_size: str = "small"):
        """Run a single benchmark test"""
        print(f"\n{'='*60}")
        print(f"Benchmark: {name}")
        print(f"{'='*60}")
        print(f"Requests: {num_requests}")
        print(f"Method: {method}")
        print(f"Payload Size: {payload_size}")
        print(f"Endpoint: {endpoint}")
        
        # Generate test data
        requests = self._generate_requests(num_requests, method, payload_size)
        
        # Warm-up run
        print("\nWarming up...")
        try:
            self.client.execute_requests(endpoint, method, requests[:min(10, num_requests)])
        except:
            pass
        
        # Actual benchmark
        print("Running benchmark...")
        python_start = time.perf_counter()
        
        try:
            results, metrics = self.client.execute_requests(endpoint, method, requests)
            python_end = time.perf_counter()
            
            python_total = (python_end - python_start) * 1000.0
            
            # Calculate statistics
            avg_latency = metrics['execution_duration_ms'] / metrics['request_count']
            throughput = metrics['request_count'] / (metrics['total_duration_ms'] / 1000.0)
            
            result = {
                'name': name,
                'num_requests': num_requests,
                'method': method,
                'payload_size': payload_size,
                'python_total_ms': python_total,
                'rust_total_ms': metrics['total_duration_ms'],
                'execution_ms': metrics['execution_duration_ms'],
                'parse_ms': metrics['parse_duration_ms'],
                'deser_ms': metrics['deserialization_duration_ms'],
                'avg_latency_ms': avg_latency,
                'throughput_rps': throughput,
                'success': True
            }
            
            self.results.append(result)
            self._print_results(result)
            
        except Exception as e:
            print(f"❌ Benchmark failed: {e}")
            self.results.append({
                'name': name,
                'success': False,
                'error': str(e)
            })
    
    def _generate_requests(self, count: int, method: str, size: str):
        """Generate test requests"""
        requests = []
        
        for i in range(count):
            if method == "GET":
                payload = "{}"
                query_params = {"id": str(i), "test": "benchmark"}
            else:  # POST
                if size == "small":
                    payload = json.dumps({"id": i, "data": "test"})
                elif size == "medium":
                    payload = json.dumps({
                        "id": i,
                        "data": "x" * 100,
                        "metadata": {"key1": "value1", "key2": "value2"}
                    })
                else:  # large
                    payload = json.dumps({
                        "id": i,
                        "data": "x" * 1000,
                        "items": [{"field": f"value{j}"} for j in range(20)]
                    })
                query_params = {"batch": "test"}
            
            requests.append((payload, query_params))
        
        return requests
    
    def _print_results(self, result: Dict):
        """Pretty print benchmark results"""
        print("\n" + "─" * 60)
        print("RESULTS")
        print("─" * 60)
        print(f"✓ Total Requests:     {result['num_requests']}")
        print(f"✓ Python Total:       {result['python_total_ms']:.2f} ms")
        print(f"✓ Rust Total:         {result['rust_total_ms']:.2f} ms")
        print(f"  - Parse:            {result['parse_ms']:.2f} ms")
        print(f"  - Execution:        {result['execution_ms']:.2f} ms")
        print(f"  - Deserialization:  {result['deser_ms']:.2f} ms")
        print(f"✓ Avg Latency:        {result['avg_latency_ms']:.3f} ms/req")
        print(f"✓ Throughput:         {result['throughput_rps']:.2f} req/s")
        print(f"✓ Overhead:           {(result['python_total_ms'] - result['rust_total_ms']):.2f} ms")
        print("─" * 60)
    
    def print_summary(self):
        """Print summary of all benchmarks"""
        print("\n" + "=" * 60)
        print("BENCHMARK SUMMARY")
        print("=" * 60)
        
        successful = [r for r in self.results if r.get('success', False)]
        
        if not successful:
            print("No successful benchmarks")
            return
        
        print(f"\nTotal Benchmarks: {len(self.results)}")
        print(f"Successful: {len(successful)}")
        print(f"Failed: {len(self.results) - len(successful)}")
        
        print("\n" + "-" * 60)
        print(f"{'Benchmark':<30} {'Reqs':<8} {'Latency':<12} {'Throughput':<15}")
        print("-" * 60)
        
        for r in successful:
            print(f"{r['name']:<30} {r['num_requests']:<8} "
                  f"{r['avg_latency_ms']:.3f} ms   {r['throughput_rps']:.2f} req/s")
        
        print("=" * 60)


def main():
    print("HTTP Parallel Client - Comprehensive Benchmark")
    print("=" * 60)
    
    # Initialize client
    client = rust_http_parallel.HttpClient(timeout_secs=30, max_connections=200)
    benchmark = Benchmark(client)
    
    # Run various benchmark scenarios
    scenarios = [
        ("Small GET (10 reqs)", "http://localhost/api/get", "GET", 10, "small"),
        ("Medium GET (50 reqs)", "http://localhost/api/get", "GET", 50, "small"),
        ("Large GET (100 reqs)", "http://localhost/api/get", "GET", 100, "small"),
        ("Stress GET (500 reqs)", "http://localhost/api/get", "GET", 500, "small"),
        ("Small POST (10 reqs)", "http://localhost/api/post", "POST", 10, "small"),
        ("Medium POST (50 reqs)", "http://localhost/api/post", "POST", 50, "medium"),
        ("Large POST (100 reqs)", "http://localhost/api/post", "POST", 100, "large"),
        ("Mixed Load (200 reqs)", "http://localhost/api/post", "POST", 200, "medium"),
    ]
    
    for name, endpoint, method, count, size in scenarios:
        benchmark.run_benchmark(name, endpoint, method, count, size)
        time.sleep(1)  # Brief pause between benchmarks
    
    # Print summary
    benchmark.print_summary()
    
    # Print Prometheus metrics
    print("\n" + "=" * 60)
    print("PROMETHEUS METRICS")
    print("=" * 60)
    metrics = client.get_metrics()
    print(metrics)


if __name__ == "__main__":
    main()
