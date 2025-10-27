#!/usr/bin/env python3
"""
Test script to generate metrics for Prometheus and Grafana learning
This script will make requests to generate data you can visualize
"""
import rust_http_parallel
import time
import json
import requests
from datetime import datetime

def print_section(title):
    """Print a nice section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60 + "\n")

def test_basic_requests():
    """Test 1: Basic HTTP requests to generate metrics"""
    print_section("Test 1: Basic HTTP Requests")
    
    client = rust_http_parallel.HttpClient(30, 100)
    
    # Prepare some test requests
    requests_list = []
    for i in range(5):
        payload = json.dumps({
            "user_id": i,
            "action": "test_monitoring",
            "timestamp": datetime.now().isoformat()
        })
        requests_list.append((payload, {"test_id": str(i)}))
    
    print(f"📤 Sending {len(requests_list)} POST requests...")
    
    try:
        results, metrics = client.execute_requests(
            "https://httpbin.org/post",
            "POST",
            requests_list
        )
        
        print(f"✅ Completed {len(results)} requests")
        print(f"\n📊 Metrics returned:")
        for key, value in metrics.items():
            print(f"   {key}: {value:.4f}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def test_batch_operations():
    """Test 2: Batch operations with different sizes"""
    print_section("Test 2: Batch Operations (Different Sizes)")
    
    client = rust_http_parallel.HttpClient(30, 100)
    
    batch_sizes = [3, 7, 10]
    
    for size in batch_sizes:
        print(f"\n📦 Testing batch size: {size}")
        
        requests_list = []
        for i in range(size):
            payload = json.dumps({"batch_test": i})
            requests_list.append((payload, {}))
        
        try:
            results, metrics = client.execute_requests(
                "https://httpbin.org/post",
                "POST",
                requests_list
            )
            print(f"   ✅ Batch completed in {metrics.get('total_duration_ms', 0):.2f}ms")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        time.sleep(2)  # Pause between batches

def test_mixed_methods():
    """Test 3: Mix of GET and POST requests"""
    print_section("Test 3: Mixed HTTP Methods")
    
    client = rust_http_parallel.HttpClient(30, 100)
    
    # POST requests
    print("📤 Sending POST requests...")
    post_requests = [(json.dumps({"type": "POST"}), {}) for _ in range(3)]
    
    try:
        results, _ = client.execute_requests(
            "https://httpbin.org/post",
            "POST",
            post_requests
        )
        print(f"   ✅ {len(results)} POST requests completed")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    time.sleep(1)
    
    # GET requests
    print("📥 Sending GET requests...")
    get_requests = [("", {"param": str(i)}) for i in range(3)]
    
    try:
        results, _ = client.execute_requests(
            "https://httpbin.org/get",
            "GET",
            get_requests
        )
        print(f"   ✅ {len(results)} GET requests completed")
    except Exception as e:
        print(f"   ❌ Error: {e}")

def check_metrics_endpoint():
    """Test 4: Check the raw metrics from the metrics server"""
    print_section("Test 4: Check Metrics Endpoint")
    
    try:
        response = requests.get("http://localhost:9090/metrics", timeout=5)
        
        if response.status_code == 200:
            print("✅ Metrics server is running!")
            print("\n📊 Sample metrics (first 15 lines):\n")
            
            lines = response.text.split('\n')
            for i, line in enumerate(lines[:15]):
                if line and not line.startswith('#'):
                    print(f"   {line}")
            
            print(f"\n... (showing 15 of {len(lines)} total lines)")
            
            # Count different metric types
            counter_count = sum(1 for line in lines if 'http_request_total' in line and not line.startswith('#'))
            histogram_count = sum(1 for line in lines if 'http_request_duration_seconds' in line and not line.startswith('#'))
            
            print(f"\n📈 Metric counts:")
            print(f"   Request counters: {counter_count}")
            print(f"   Duration histograms: {histogram_count}")
            
        else:
            print(f"❌ Metrics server returned status code: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to metrics server!")
        print("   Make sure metrics_server.py is running on port 9090")
        print("   Start it with: python metrics_server.py")
    except Exception as e:
        print(f"❌ Error: {e}")

def continuous_load_test(duration_seconds=30):
    """Test 5: Generate continuous load for visualization"""
    print_section(f"Test 5: Continuous Load ({duration_seconds} seconds)")
    
    print(f"⏱️  Generating traffic for {duration_seconds} seconds...")
    print("   Open Grafana to watch metrics in real-time!")
    print("   Dashboard: http://localhost:3000")
    
    client = rust_http_parallel.HttpClient(30, 100)
    start_time = time.time()
    request_count = 0
    
    try:
        while time.time() - start_time < duration_seconds:
            # Generate small batches continuously
            requests_list = [
                (json.dumps({"iteration": request_count + i}), {})
                for i in range(3)
            ]
            
            try:
                results, _ = client.execute_requests(
                    "https://httpbin.org/post",
                    "POST",
                    requests_list
                )
                request_count += len(results)
                
                # Progress indicator
                elapsed = time.time() - start_time
                print(f"\r   Progress: {elapsed:.0f}s / {duration_seconds}s | Requests: {request_count}", end="")
                
            except Exception as e:
                print(f"\n   ⚠️  Request failed: {e}")
            
            time.sleep(2)  # Small delay between batches
        
        print(f"\n\n✅ Load test completed!")
        print(f"   Total requests sent: {request_count}")
        print(f"   Average rate: {request_count/duration_seconds:.2f} req/s")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Load test interrupted by user")
        print(f"   Requests sent before stopping: {request_count}")

def main():
    """Main test runner"""
    print("\n" + "🎓 PROMETHEUS & GRAFANA LEARNING - TEST SCRIPT ".center(60, "="))
    print("\nThis script generates HTTP requests to create metrics data")
    print("You can visualize this data in Grafana dashboards!\n")
    
    print("📋 Available Tests:")
    print("   1. Basic HTTP Requests (quick)")
    print("   2. Batch Operations (different sizes)")
    print("   3. Mixed HTTP Methods (GET & POST)")
    print("   4. Check Metrics Endpoint")
    print("   5. Continuous Load Test (30 seconds)")
    print("   6. Run All Tests")
    print("   7. Exit")
    
    while True:
        try:
            choice = input("\n👉 Select test (1-7): ").strip()
            
            if choice == "1":
                test_basic_requests()
            elif choice == "2":
                test_batch_operations()
            elif choice == "3":
                test_mixed_methods()
            elif choice == "4":
                check_metrics_endpoint()
            elif choice == "5":
                continuous_load_test(30)
            elif choice == "6":
                test_basic_requests()
                test_batch_operations()
                test_mixed_methods()
                check_metrics_endpoint()
                
                print("\n🚀 Want to run continuous load test to see live graphs?")
                if input("   Run 30-second load test? (y/n): ").lower() == 'y':
                    continuous_load_test(30)
            elif choice == "7":
                print("\n👋 Goodbye! Happy monitoring!\n")
                break
            else:
                print("❌ Invalid choice. Please enter 1-7.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Happy monitoring!\n")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
