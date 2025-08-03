#!/usr/bin/env python3

import json
import random
import time
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory storage for demo
users = []
requests_count = 0
start_time = datetime.now()

@app.route('/')
def home():
    """Simple health check endpoint."""
    global requests_count
    requests_count += 1
    
    return jsonify({
        "message": "Test API for K6 Performance Testing",
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "requests_served": requests_count,
        "uptime_seconds": (datetime.now() - start_time).total_seconds()
    })

@app.route('/health')
def health():
    """Ultra-fast health check."""
    return jsonify({"status": "ok"})

@app.route('/fast')
def fast():
    """Fast endpoint - immediate response."""
    return jsonify({
        "endpoint": "fast",
        "response_time": "immediate",
        "data": "This is a fast response"
    })

@app.route('/slow')
def slow():
    """Slow endpoint - 1-2 second delay."""
    delay = random.uniform(1.0, 2.0)
    time.sleep(delay)
    
    return jsonify({
        "endpoint": "slow", 
        "delay_seconds": round(delay, 2),
        "message": "This response was intentionally delayed"
    })

@app.route('/variable')
def variable():
    """Variable response time endpoint."""
    delay = random.uniform(0.1, 1.5)
    time.sleep(delay)
    
    return jsonify({
        "endpoint": "variable",
        "delay_seconds": round(delay, 2),
        "random_data": random.randint(1, 1000)
    })

@app.route('/error')
def error_endpoint():
    """Endpoint that randomly returns errors."""
    if random.random() < 0.3:  # 30% error rate
        return jsonify({"error": "Random server error"}), 500
    
    return jsonify({
        "endpoint": "error",
        "message": "Success response",
        "luck": "You were lucky this time!"
    })

@app.route('/users', methods=['GET'])
def get_users():
    """Get all users."""
    return jsonify({
        "users": users,
        "total": len(users)
    })

@app.route('/users', methods=['POST'])
def create_user():
    """Create a new user."""
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({"error": "Name is required"}), 400
    
    user = {
        "id": len(users) + 1,
        "name": data['name'],
        "email": data.get('email', ''),
        "created_at": datetime.now().isoformat()
    }
    
    users.append(user)
    
    return jsonify(user), 201

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user."""
    user = next((u for u in users if u['id'] == user_id), None)
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    return jsonify(user)

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update a user."""
    user = next((u for u in users if u['id'] == user_id), None)
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    if data:
        user.update(data)
        user['updated_at'] = datetime.now().isoformat()
    
    return jsonify(user)

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete a user."""
    global users
    user = next((u for u in users if u['id'] == user_id), None)
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    users = [u for u in users if u['id'] != user_id]
    
    return jsonify({"message": "User deleted successfully"})

@app.route('/load/<int:size>')
def load_test(size):
    """Generate response with specified data size (KB)."""
    # Generate data of approximately 'size' KB
    data_chunk = "x" * 1024  # 1KB chunk
    response_data = {
        "size_kb": size,
        "data": data_chunk * size
    }
    
    return jsonify(response_data)

@app.route('/cpu-intensive')
def cpu_intensive():
    """CPU-intensive endpoint."""
    # Simulate CPU work
    result = 0
    for i in range(100000):
        result += i * i
    
    return jsonify({
        "endpoint": "cpu-intensive",
        "result": result,
        "message": "CPU intensive operation completed"
    })

@app.route('/memory')
def memory_test():
    """Endpoint that uses some memory."""
    # Create a list with some data
    data = list(range(10000))
    processed = [x * 2 for x in data]
    
    return jsonify({
        "endpoint": "memory",
        "processed_items": len(processed),
        "sample": processed[:10]
    })

@app.route('/stats')
def stats():
    """API statistics."""
    return jsonify({
        "total_requests": requests_count,
        "uptime_seconds": (datetime.now() - start_time).total_seconds(),
        "users_count": len(users),
        "endpoints": [
            "/",
            "/health", 
            "/fast",
            "/slow",
            "/variable",
            "/error",
            "/users",
            "/load/<size>",
            "/cpu-intensive",
            "/memory",
            "/stats"
        ]
    })

if __name__ == '__main__':
    print("🚀 Starting Test API Server...")
    print("📍 Available endpoints:")
    print("   GET  /           - Main endpoint with stats")
    print("   GET  /health     - Fast health check")
    print("   GET  /fast       - Fast response")
    print("   GET  /slow       - Slow response (1-2s)")
    print("   GET  /variable   - Variable response time")
    print("   GET  /error      - Random errors (30% rate)")
    print("   GET  /users      - Get all users")
    print("   POST /users      - Create user")
    print("   GET  /users/<id> - Get specific user")
    print("   PUT  /users/<id> - Update user")
    print("   DEL  /users/<id> - Delete user")
    print("   GET  /load/<kb>  - Generate response of <kb> size")
    print("   GET  /cpu-intensive - CPU heavy endpoint")
    print("   GET  /memory     - Memory usage endpoint")
    print("   GET  /stats      - API statistics")
    print()
    print("🔗 Server will be available at: http://localhost:5000")
    
    app.run(host='0.0.0.0', port=5000, debug=True)