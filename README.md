# Test API for K6 MCP Server

Simple HTTP API service for testing the K6 MCP server.

## Getting Started

### 1. Install Dependencies
```bash
cd test-api
pip install -r requirements.txt
```

### 2. Start Server
```bash
python app.py
```

Server will be available at: `http://localhost:5000`

## Available Endpoints

### 📊 Basic Endpoints
- `GET /` - Main endpoint with statistics
- `GET /health` - Fast health check
- `GET /stats` - API statistics

### ⚡ Performance Testing Endpoints

#### `GET /fast`
- Immediate response
- Perfect for baseline tests

#### `GET /slow` 
- 1-2 second delay
- Performance test for slow responses

#### `GET /variable`
- Random delay 0.1-1.5s
- Variable performance testing

#### `GET /error`
- 30% chance of 500 error
- Error resilience testing

### 🔧 Load Testing Endpoints

#### `GET /load/<size>`
- Generates response of `<size>` KB
- Example: `/load/100` = ~100KB response
- Data transfer testing

#### `GET /cpu-intensive`
- CPU intensive operations
- Processor load testing

#### `GET /memory`
- Memory operations
- RAM usage testing

### 👥 CRUD API for Users

#### `GET /users`
- Get all users

#### `POST /users`
- Create new user
- Body: `{"name": "John Doe", "email": "john@example.com"}`

#### `GET /users/<id>`
- Get user by ID

#### `PUT /users/<id>`
- Update user

#### `DELETE /users/<id>`
- Delete user

## K6 Test Examples

### Test 1: Basic Performance Test
```json
{
  "url": "http://localhost:5000/fast",
  "method": "GET",
  "load_pattern": "constant",
  "duration": "30s",
  "virtual_users": 10
}
```

### Test 2: Test with Performance Thresholds
```json
{
  "url": "http://localhost:5000/health",
  "method": "GET", 
  "load_pattern": "ramp_up",
  "duration": "2m",
  "virtual_users": 50,
  "thresholds": {
    "http_req_duration": "p(95)<100",
    "http_req_failed": "rate<0.01"
  }
}
```

### Test 3: POST Test with Payload
```json
{
  "url": "http://localhost:5000/users",
  "method": "POST",
  "payload": {
    "name": "Test User",
    "email": "test@example.com"
  },
  "load_pattern": "constant",
  "duration": "1m",
  "virtual_users": 5
}
```

### Test 4: Spike Test for Error Endpoint
```json
{
  "url": "http://localhost:5000/error",
  "method": "GET",
  "load_pattern": "spike", 
  "duration": "3m",
  "virtual_users": 100,
  "thresholds": {
    "http_req_duration": "p(95)<1000",
    "http_req_failed": "rate<0.5"
  }
}
```

### Test 5: Slow Endpoint Test
```json
{
  "url": "http://localhost:5000/slow",
  "method": "GET",
  "load_pattern": "ramp_up",
  "duration": "2m", 
  "virtual_users": 20,
  "thresholds": {
    "http_req_duration": "p(95)<3000"
  }
}
```

### Test 6: Data Transfer Test
```json
{
  "url": "http://localhost:5000/load/50",
  "method": "GET",
  "load_pattern": "constant",
  "duration": "1m",
  "virtual_users": 15
}
```

## Monitoring

During tests you can check server statistics:
- `GET /stats` - general statistics
- `GET /` - request count and uptime

## Debugging

Server runs in debug mode, so all requests are logged to console.

## Endpoint Characteristics

| Endpoint | Response Time | Error Rate | Use Case |
|----------|---------------|------------|----------|
| /health | ~1ms | 0% | Baseline test |
| /fast | ~5ms | 0% | Fast API test |
| /slow | 1000-2000ms | 0% | Slow response test |
| /variable | 100-1500ms | 0% | Variable performance |
| /error | ~10ms | 30% | Error handling test |
| /cpu-intensive | ~50ms | 0% | CPU load test |
| /memory | ~20ms | 0% | Memory test |
| /load/X | ~X*2ms | 0% | Data transfer test |

This variety allows you to test different performance scenarios!