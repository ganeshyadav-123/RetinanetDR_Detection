# API Documentation - Diabetic Retinopathy Detection

## Overview

The Diabetic Retinopathy Detection Web Application provides REST API endpoints for programmatic access to the detection functionality.

## Base URL

```
http://localhost:5000
```

## Endpoints

### 1. Image Detection

**Endpoint**: `POST /api/detect`

**Description**: Analyze a retinal image and detect diabetic retinopathy.

**Content-Type**: `multipart/form-data`

**Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| file | File | Yes | Retinal image file (PNG, JPG, JPEG, GIF, BMP) |

**Supported Formats**:
- PNG (recommended)
- JPEG/JPG
- GIF
- BMP

**Max File Size**: 16MB

**Example Request**:
```bash
curl -X POST http://localhost:5000/api/detect \
  -F "file=@retinal_image.jpg"
```

**Example Response** (Success):
```json
{
  "success": true,
  "prediction": 0,
  "confidence": 0.9523,
  "probabilities": [
    0.9523,
    0.0352,
    0.0098,
    0.0021,
    0.0006
  ],
  "class_info": {
    "name": "No DR",
    "label": "No Diabetic Retinopathy",
    "severity": "Normal",
    "color": "success",
    "icon": "✓",
    "description": "No signs of diabetic retinopathy detected. Continue with regular eye checkups."
  },
  "filename": "20231015_120530_retinal_image.jpg",
  "timestamp": "2023-10-15T12:05:30.123456"
}
```

**Response Fields**:
| Field | Type | Description |
|-------|------|-------------|
| success | Boolean | Request success status |
| prediction | Integer | Predicted class (0-4) |
| confidence | Float | Confidence score (0-1) |
| probabilities | Array | Probability for each class |
| class_info | Object | Information about predicted class |
| filename | String | Saved filename |
| timestamp | String | ISO format timestamp |

**Error Response**:
```json
{
  "success": false,
  "error": "Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP"
}
```

**Status Codes**:
| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad request (invalid file) |
| 500 | Server error |

---

### 2. Class Information

**Endpoint**: `GET /api/class-info`

**Description**: Get information about all classification levels.

**Parameters**: None

**Example Request**:
```bash
curl http://localhost:5000/api/class-info
```

**Example Response**:
```json
{
  "success": true,
  "classes": {
    "0": {
      "name": "No DR",
      "label": "No Diabetic Retinopathy",
      "severity": "Normal",
      "color": "success",
      "icon": "✓",
      "description": "No signs of diabetic retinopathy detected..."
    },
    "1": {
      "name": "Mild",
      "label": "Mild NPDR",
      "severity": "Mild",
      "color": "info",
      "icon": "⚠",
      "description": "Mild nonproliferative diabetic retinopathy..."
    },
    "2": {
      "name": "Moderate",
      "label": "Moderate NPDR",
      "severity": "Moderate",
      "color": "warning",
      "icon": "⚠",
      "description": "Moderate nonproliferative diabetic retinopathy..."
    },
    "3": {
      "name": "Severe",
      "label": "Severe NPDR",
      "severity": "Severe",
      "color": "danger",
      "icon": "⚠",
      "description": "Severe nonproliferative diabetic retinopathy..."
    },
    "4": {
      "name": "PDR",
      "label": "Proliferative DR",
      "severity": "Critical",
      "color": "danger",
      "icon": "●",
      "description": "Proliferative diabetic retinopathy..."
    }
  }
}
```

**Status Codes**: 200, 500

---

### 3. Detection History

**Endpoint**: `GET /api/history`

**Description**: Get recent detection history.

**Parameters**: None

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| limit | Integer | Max results (default: 10) |

**Example Request**:
```bash
curl http://localhost:5000/api/history
```

**Example Response**:
```json
{
  "success": true,
  "history": [
    {
      "filename": "20231015_120530_image.jpg",
      "timestamp": 1697361930.123456,
      "size": 2048576
    },
    {
      "filename": "20231015_120000_image.jpg",
      "timestamp": 1697361600.789012,
      "size": 1048576
    }
  ]
}
```

**Status Codes**: 200, 500

---

### 4. Health Check

**Endpoint**: `GET /api/health`

**Description**: Check application health and status.

**Parameters**: None

**Example Request**:
```bash
curl http://localhost:5000/api/health
```

**Example Response**:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "device": "cuda"
}
```

**Response Fields**:
| Field | Type | Description |
|-------|------|-------------|
| status | String | Service status ("healthy", "degraded", "unhealthy") |
| model_loaded | Boolean | Whether model is loaded |
| device | String | Device in use ("cuda" or "cpu") |

**Status Codes**: 200, 500

---

## Classification Levels

### Level 0 - No DR
- **Name**: No Diabetic Retinopathy
- **Severity**: Normal
- **Description**: No signs of diabetic retinopathy detected

### Level 1 - Mild NPDR
- **Name**: Mild Nonproliferative Diabetic Retinopathy
- **Severity**: Mild
- **Description**: Microaneurysms only

### Level 2 - Moderate NPDR
- **Name**: Moderate Nonproliferative Diabetic Retinopathy
- **Severity**: Moderate
- **Description**: More than microaneurysms but less than severe

### Level 3 - Severe NPDR
- **Name**: Severe Nonproliferative Diabetic Retinopathy
- **Severity**: Severe
- **Description**: Severe nonproliferative changes

### Level 4 - PDR
- **Name**: Proliferative Diabetic Retinopathy
- **Severity**: Critical
- **Description**: Proliferative changes with abnormal vessel growth

---

## Error Handling

### Error Response Format

```json
{
  "success": false,
  "error": "Error description"
}
```

### Common Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "No file provided" | File not included in request | Include file in multipart request |
| "No file selected" | Empty file field | Select a valid image file |
| "Invalid file type" | Unsupported format | Use PNG, JPG, JPEG, GIF, or BMP |
| "File size exceeds limit" | File > 16MB | Reduce file size |
| "Failed to preprocess image" | Image processing error | Try a different image |
| "Prediction error" | Model inference failed | Check server logs |
| "Model not loaded" | Model initialization failed | Restart application |

---

## Usage Examples

### Python Example

```python
import requests

# Upload image for detection
files = {'file': open('retinal_image.jpg', 'rb')}
response = requests.post('http://localhost:5000/api/detect', files=files)

if response.status_code == 200:
    result = response.json()
    if result['success']:
        print(f"Prediction: {result['class_info']['label']}")
        print(f"Confidence: {result['confidence']:.2%}")
    else:
        print(f"Error: {result['error']}")
else:
    print(f"HTTP Error: {response.status_code}")

# Get class information
response = requests.get('http://localhost:5000/api/class-info')
classes = response.json()['classes']
print(classes)

# Check health
response = requests.get('http://localhost:5000/api/health')
health = response.json()
print(f"Status: {health['status']}")
print(f"Model Loaded: {health['model_loaded']}")
```

### JavaScript Example

```javascript
// Upload image for detection
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('http://localhost:5000/api/detect', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => {
  if (data.success) {
    console.log('Prediction:', data.class_info.label);
    console.log('Confidence:', (data.confidence * 100).toFixed(2) + '%');
  } else {
    console.error('Error:', data.error);
  }
});

// Get class information
fetch('http://localhost:5000/api/class-info')
  .then(response => response.json())
  .then(data => console.log(data.classes));

// Health check
fetch('http://localhost:5000/api/health')
  .then(response => response.json())
  .then(health => console.log('Model loaded:', health.model_loaded));
```

### cURL Examples

```bash
# Detect DR
curl -X POST http://localhost:5000/api/detect \
  -F "file=@image.jpg"

# Get class info
curl http://localhost:5000/api/class-info

# Get history
curl http://localhost:5000/api/history

# Health check
curl http://localhost:5000/api/health

# Pretty print JSON
curl -s http://localhost:5000/api/health | jq
```

---

## Rate Limiting

Currently, there is no rate limiting. Implement as needed for production:

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/detect', methods=['POST'])
@limiter.limit("10 per minute")
def detect():
    # Implementation
```

---

## CORS Configuration

By default, CORS is enabled for all origins. For production, configure:

```python
from flask_cors import CORS

CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["GET", "POST"],
        "allow_headers": ["Content-Type"]
    }
})
```

---

## Authentication

For production deployment, add authentication:

```python
from flask import request
from functools import wraps

def require_api_key(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or not is_valid_key(api_key):
            return {'error': 'Invalid API key'}, 401
        return f(*args, **kwargs)
    return decorated
```

---

## Performance Metrics

### Expected Response Times

| Metric | Value |
|--------|-------|
| Inference Time | < 1 second |
| Upload Processing | < 500ms |
| Total Response | < 2 seconds |

### Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 2 cores | 4+ cores |
| RAM | 2GB | 8GB+ |
| GPU | None | NVIDIA GTX 1060+ |
| Disk | 500MB | 2GB |

---

## Version History

### v1.0.0 (Current)
- Initial release
- 5-class classification
- Real-time analysis
- REST API endpoints

---

## Support

For API-related questions or issues:
- Email: api@retinacare.com
- Documentation: See this document
- GitHub Issues: [Link to repository]

---

**Last Updated**: December 2025
**API Version**: 1.0.0
