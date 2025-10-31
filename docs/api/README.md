# API Documentation

## Overview

The Motorcycle Touring App API provides endpoints for route planning, ride tracking, and community features. This documentation is designed to be AI-friendly with clear examples and comprehensive descriptions.

## Base URL

```
Production: https://api.motorcycletouring.app/v1
Development: http://localhost:8000/v1
```

## Authentication

All API requests require authentication using an API key.

```http
Authorization: Bearer YOUR_API_KEY
```

Get your API key from the [Developer Portal](https://portal.motorcycletouring.app).

## Rate Limiting

- **Free Tier**: 100 requests per hour
- **Pro Tier**: 1,000 requests per hour
- **Enterprise**: Custom limits

Rate limit headers are included in all responses:
```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1630454400
```

## Error Handling

### Error Response Format

All errors follow a consistent format:

```json
{
  "error": {
    "code": "INVALID_REQUEST",
    "message": "Human-readable error description",
    "details": {
      "field": "waypoints",
      "issue": "At least 2 waypoints required"
    }
  }
}
```

### Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_REQUEST` | 400 | Request validation failed |
| `UNAUTHORIZED` | 401 | Missing or invalid API key |
| `FORBIDDEN` | 403 | API key lacks required permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Server error |

## Routes API

### Calculate Route

Calculate distance and metrics for a route.

**Endpoint:** `POST /routes/calculate`

**Request Body:**
```json
{
  "waypoints": [
    {
      "lat": 51.5074,
      "lon": -0.1278,
      "name": "London" 
    },
    {
      "lat": 48.8566,
      "lon": 2.3522,
      "name": "Paris"
    }
  ],
  "options": {
    "avoid_highways": false,
    "avoid_tolls": false,
    "average_speed_kmh": 60
  }
}
```

**Response:** `200 OK`
```json
{
  "route_id": "route_abc123",
  "distance_km": 344.23,
  "estimated_duration_hours": 6.5,
  "waypoint_count": 2,
  "created_at": "2025-10-31T12:00:00Z",
  "segments": [
    {
      "start": {"lat": 51.5074, "lon": -0.1278, "name": "London"},
      "end": {"lat": 48.8566, "lon": 2.3522, "name": "Paris"},
      "distance_km": 344.23
    }
  ]
}
```

**Example (cURL):**
```bash
curl -X POST https://api.motorcycletouring.app/v1/routes/calculate \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "waypoints": [
      {"lat": 51.5074, "lon": -0.1278, "name": "London"},
      {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
    ]
  }'
```

**Example (Python):**
```python
import requests

url = "https://api.motorcycletouring.app/v1/routes/calculate"
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}
data = {
    "waypoints": [
        {"lat": 51.5074, "lon": -0.1278, "name": "London"},
        {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
    ]
}

response = requests.post(url, json=data, headers=headers)
route = response.json()
print(f"Distance: {route['distance_km']} km")
```

**Example (JavaScript):**
```javascript
const response = await fetch(
  'https://api.motorcycletouring.app/v1/routes/calculate',
  {
    method: 'POST',
    headers: {
      'Authorization': 'Bearer YOUR_API_KEY',
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      waypoints: [
        {lat: 51.5074, lon: -0.1278, name: 'London'},
        {lat: 48.8566, lon: 2.3522, name: 'Paris'}
      ]
    })
  }
);

const route = await response.json();
console.log(`Distance: ${route.distance_km} km`);
```

---

### Optimize Route with AI

Use AI to optimize a route based on preferences.

**Endpoint:** `POST /routes/optimize`

**Request Body:**
```json
{
  "waypoints": [
    {"lat": 51.5074, "lon": -0.1278, "name": "London"},
    {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
  ],
  "preferences": ["scenic", "safe"],
  "motorcycle_type": "adventure",
  "experience_level": "intermediate",
  "avoid": ["highways", "tolls"]
}
```

**Response:** `200 OK`
```json
{
  "route_id": "route_xyz789",
  "optimized_waypoints": [
    {"lat": 51.5074, "lon": -0.1278, "name": "London"},
    {"lat": 51.28, "lon": 1.08, "name": "Canterbury"},
    {"lat": 50.85, "lon": 4.35, "name": "Brussels"},
    {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
  ],
  "scenic_score": 85,
  "difficulty_level": "moderate",
  "estimated_duration_hours": 12.5,
  "recommendations": [
    "Consider stopping in Canterbury for lunch",
    "Take coastal route through Dover for better scenery"
  ],
  "warnings": [
    "Narrow roads near Canterbury - reduce speed"
  ],
  "points_of_interest": [
    {
      "name": "Canterbury Cathedral",
      "lat": 51.28,
      "lon": 1.08,
      "type": "attraction",
      "description": "Historic cathedral and UNESCO site"
    }
  ]
}
```

**Example (Python):**
```python
import requests

url = "https://api.motorcycletouring.app/v1/routes/optimize"
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}
data = {
    "waypoints": [
        {"lat": 51.5074, "lon": -0.1278, "name": "London"},
        {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
    ],
    "preferences": ["scenic"],
    "motorcycle_type": "touring",
    "experience_level": "intermediate"
}

response = requests.post(url, json=data, headers=headers)
optimized = response.json()

print(f"Scenic Score: {optimized['scenic_score']}/100")
print(f"Difficulty: {optimized['difficulty_level']}")
print("\nRecommendations:")
for rec in optimized['recommendations']:
    print(f"  - {rec}")
```

---

### Get Route

Retrieve a previously calculated route.

**Endpoint:** `GET /routes/{route_id}`

**Parameters:**
- `route_id` (path, required): Unique route identifier

**Response:** `200 OK`
```json
{
  "route_id": "route_abc123",
  "distance_km": 344.23,
  "estimated_duration_hours": 6.5,
  "waypoints": [...],
  "created_at": "2025-10-31T12:00:00Z",
  "updated_at": "2025-10-31T12:00:00Z"
}
```

**Example (cURL):**
```bash
curl -X GET https://api.motorcycletouring.app/v1/routes/route_abc123 \
  -H "Authorization: Bearer YOUR_API_KEY"
```

---

### List Routes

List all routes for the authenticated user.

**Endpoint:** `GET /routes`

**Query Parameters:**
- `page` (optional): Page number (default: 1)
- `per_page` (optional): Results per page (default: 20, max: 100)
- `sort` (optional): Sort field (created_at, distance_km, duration)
- `order` (optional): Sort order (asc, desc)

**Response:** `200 OK`
```json
{
  "routes": [
    {
      "route_id": "route_abc123",
      "name": "London to Paris",
      "distance_km": 344.23,
      "waypoint_count": 2,
      "created_at": "2025-10-31T12:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total_pages": 5,
    "total_routes": 93
  }
}
```

**Example (Python):**
```python
import requests

url = "https://api.motorcycletouring.app/v1/routes"
headers = {"Authorization": "Bearer YOUR_API_KEY"}
params = {
    "page": 1,
    "per_page": 10,
    "sort": "created_at",
    "order": "desc"
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

for route in data['routes']:
    print(f"{route['name']}: {route['distance_km']} km")
```

---

## Webhooks

Subscribe to events in the Motorcycle Touring App.

### Available Events

- `route.created` - New route created
- `route.updated` - Route modified
- `ride.started` - Ride tracking started
- `ride.completed` - Ride tracking completed

### Webhook Payload

All webhooks send a POST request with this format:

```json
{
  "event": "route.created",
  "timestamp": "2025-10-31T12:00:00Z",
  "data": {
    "route_id": "route_abc123",
    "distance_km": 344.23,
    ...
  }
}
```

### Webhook Security

Verify webhook authenticity using the signature header:

```python
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    """
    Verify webhook signature.
    
    Args:
        payload: Raw request body (bytes)
        signature: X-Webhook-Signature header value
        secret: Your webhook secret
        
    Returns:
        True if signature is valid
    """
    expected = hmac.new(
        secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(expected, signature)
```

## Best Practices

### 1. Use Pagination

Always use pagination for list endpoints to avoid timeouts and large responses:

```python
def fetch_all_routes(api_key):
    """Fetch all routes with pagination."""
    routes = []
    page = 1
    
    while True:
        response = requests.get(
            f"{BASE_URL}/routes",
            headers={"Authorization": f"Bearer {api_key}"},
            params={"page": page, "per_page": 100}
        )
        data = response.json()
        routes.extend(data['routes'])
        
        if page >= data['pagination']['total_pages']:
            break
        page += 1
    
    return routes
```

### 2. Handle Rate Limits

Implement exponential backoff when rate limited:

```python
import time

def api_request_with_retry(url, **kwargs):
    """Make API request with automatic retry on rate limit."""
    max_retries = 3
    retry_delay = 1
    
    for attempt in range(max_retries):
        response = requests.get(url, **kwargs)
        
        if response.status_code == 429:  # Rate limited
            time.sleep(retry_delay)
            retry_delay *= 2  # Exponential backoff
            continue
            
        return response
    
    raise Exception("Max retries exceeded")
```

### 3. Cache Responses

Cache route calculations to avoid repeated API calls:

```python
from functools import lru_cache
import json

@lru_cache(maxsize=100)
def get_route_cached(waypoints_json):
    """
    Get route with caching.
    
    Args:
        waypoints_json: JSON string of waypoints (for cache key)
    """
    waypoints = json.loads(waypoints_json)
    response = requests.post(
        f"{BASE_URL}/routes/calculate",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={"waypoints": waypoints}
    )
    return response.json()

# Usage
waypoints = [{"lat": 51.5, "lon": -0.1}, ...]
route = get_route_cached(json.dumps(waypoints))
```

### 4. Validate Input

Always validate input before sending to API:

```python
def validate_waypoints(waypoints):
    """Validate waypoints before API call."""
    if not waypoints or len(waypoints) < 2:
        raise ValueError("At least 2 waypoints required")
    
    for i, wp in enumerate(waypoints):
        if 'lat' not in wp or 'lon' not in wp:
            raise ValueError(f"Waypoint {i} missing lat or lon")
        
        if not -90 <= wp['lat'] <= 90:
            raise ValueError(f"Invalid latitude at waypoint {i}")
        
        if not -180 <= wp['lon'] <= 180:
            raise ValueError(f"Invalid longitude at waypoint {i}")
```

## SDK Libraries

Official SDKs are available:

- **Python**: `pip install motorcycletouring`
- **JavaScript**: `npm install motorcycletouring`
- **Java**: Coming soon
- **Go**: Coming soon

### Python SDK Example

```python
from motorcycletouring import Client

# Initialize client
client = Client(api_key="YOUR_API_KEY")

# Calculate route
route = client.routes.calculate(
    waypoints=[
        {"lat": 51.5074, "lon": -0.1278},
        {"lat": 48.8566, "lon": 2.3522}
    ]
)

print(f"Distance: {route.distance_km} km")
```

## Support

- **Documentation**: https://docs.motorcycletouring.app
- **API Status**: https://status.motorcycletouring.app
- **Support Email**: api-support@motorcycletouring.app
- **Community Forum**: https://community.motorcycletouring.app

## Changelog

### v1.0.0 (2025-10-31)
- Initial API release
- Route calculation endpoints
- AI-powered route optimization
- Basic authentication

---

*This documentation is designed to be AI-friendly with clear structure, comprehensive examples, and consistent formatting. For updates, see our [API Changelog](https://docs.motorcycletouring.app/changelog).*
