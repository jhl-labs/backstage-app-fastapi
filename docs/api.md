# API Reference

## Endpoints

### Root

```
GET /
```

Returns a welcome message and API information.

**Response:**
```json
{
  "message": "Welcome to FastAPI Example Service",
  "version": "1.0.0",
  "docs": "/docs"
}
```

### Health Check

```
GET /health
```

Health check endpoint for Kubernetes liveness probes.

**Response:**
```json
{
  "status": "healthy"
}
```

### Readiness Check

```
GET /ready
```

Readiness check endpoint for Kubernetes readiness probes.

**Response:**
```json
{
  "status": "ready"
}
```

### Items

#### List Items

```
GET /items
```

Returns all items.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "price": 999.99,
    "description": "High-performance laptop"
  }
]
```

#### Get Item

```
GET /items/{item_id}
```

Returns a specific item by ID.

#### Create Item

```
POST /items
Content-Type: application/json

{
  "name": "New Item",
  "price": 49.99,
  "description": "Optional description"
}
```

#### Update Item

```
PUT /items/{item_id}
Content-Type: application/json

{
  "name": "Updated Item",
  "price": 59.99,
  "description": "Updated description"
}
```

#### Delete Item

```
DELETE /items/{item_id}
```

## OpenAPI Documentation

Interactive API documentation is available at:

- Swagger UI: `/docs`
- ReDoc: `/redoc`
