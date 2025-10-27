#!/usr/bin/env python3
"""
Simple Flask backend server for testing the Rust HTTP client
Provides GET and POST endpoints that nginx proxies to
"""
from flask import Flask, request, jsonify
import time
import random

app = Flask(__name__)

# Request counter for logging
request_count = 0

@app.route('/get', methods=['GET'])
def handle_get():
    """Handle GET requests with query parameters"""
    global request_count
    request_count += 1
    
    # Get query parameters
    user_id = request.args.get('user_id', 'unknown')
    action = request.args.get('action', 'unknown')
    
    # Simulate some processing time
    time.sleep(random.uniform(0.01, 0.05))
    
    response_data = {
        'status': 'success',
        'method': 'GET',
        'user_id': user_id,
        'action': action,
        'timestamp': time.time(),
        'request_number': request_count,
        'message': f'Processed GET request for user {user_id}'
    }
    
    print(f"[{request_count}] GET request - user_id: {user_id}, action: {action}")
    
    return jsonify(response_data), 200


@app.route('/post', methods=['POST'])
def handle_post():
    """Handle POST requests with JSON payloads and query parameters"""
    global request_count
    request_count += 1
    
    # Get query parameters
    action = request.args.get('action', 'unknown')
    batch = request.args.get('batch', 'unknown')
    
    # Get JSON payload
    try:
        payload = request.get_json(silent=True) or {}
    except Exception:
        payload = {}
    
    # Simulate some processing time
    time.sleep(random.uniform(0.01, 0.05))
    
    response_data = {
        'status': 'success',
        'method': 'POST',
        'action': action,
        'batch': batch,
        'received_data': payload,
        'timestamp': time.time(),
        'request_number': request_count,
        'message': f'Processed POST request for action {action}'
    }
    
    print(f"[{request_count}] POST request - action: {action}, batch: {batch}, payload: {payload.get('name', 'N/A')}")
    
    return jsonify(response_data), 200


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'backend',
        'requests_processed': request_count
    }), 200


@app.route('/', methods=['GET'])
def root():
    """Root endpoint"""
    return jsonify({
        'service': 'Rust HTTP Client Test Backend',
        'version': '1.0.0',
        'endpoints': [
            '/get - GET requests with query parameters',
            '/post - POST requests with JSON payloads',
            '/health - Health check'
        ],
        'requests_processed': request_count
    }), 200


if __name__ == '__main__':
    print("=" * 60)
    print("Starting Backend Server on port 8080")
    print("=" * 60)
    print("Endpoints:")
    print("  GET  /get   - Handle GET requests")
    print("  POST /post  - Handle POST requests")
    print("  GET  /health - Health check")
    print("=" * 60)
    
    # Run with threading enabled for better performance
    app.run(
        host='0.0.0.0',
        port=8080,
        debug=False,
        threaded=True
    )
