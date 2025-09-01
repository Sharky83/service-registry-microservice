# Service Registry Microservice

A FastAPI-based service registry for microservices architectures. Tracks available services, endpoints, health, and capabilities for dynamic discovery and routing.

## Features
- Register/deregister microservices
- Query available services and metadata
- Health checks and status reporting
- REST API for service management
- Optional: tags, versioning, load balancing

## API Endpoints
- `POST /register` — Register a new service
- `DELETE /deregister/{service_id}` — Remove a service
- `GET /services` — List all registered services
- `GET /services/{service_id}` — Get details for a specific service
- `GET /health/{service_id}` — Check health of a service

## Example Service Registration Payload
```
{
  "service_id": "encryption-service",
  "host": "encryption.local",
  "port": 3004,
  "endpoints": ["/encrypt", "/decrypt"],
  "algorithms": ["AES", "RSA"],
  "tags": ["encryption", "security"]
}
```

## Usage
1. Microservices register themselves on startup.
2. Other services query the registry to discover endpoints and capabilities.
3. Registry can be queried for health and metadata.

## Running Locally
```bash
uvicorn app.service_registry:app --reload
```

## Docker

### Build and Run with Docker Compose
```bash
docker-compose up --build -d
```

This will start both the service registry and Redis containers. You can change port mappings in `docker-compose.yml` as needed.

### Manual Docker Build/Run
```bash
docker build -t service-registry .
docker run -p 8000:8000 service-registry
```

## Testing

### Run Tests Locally
```bash
pytest
```

### Run Tests in Docker Container
```bash
docker exec service-registry-microservice-registry-1 pytest
```

## Development Notes
- A `.gitignore` file is included to keep your repository clean of build, environment, and editor artifacts.
