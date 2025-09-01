from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class ServiceRegistration(BaseModel):
    service_id: str
    host: str
    port: int
    endpoints: List[str]
    algorithms: List[str]
    tags: Optional[List[str]] = []

registry = {}

@app.post("/register")
def register_service(service: ServiceRegistration):
    registry[service.service_id] = service.dict()
    return {"status": "registered"}

@app.delete("/deregister/{service_id}")
def deregister_service(service_id: str):
    registry.pop(service_id, None)
    return {"status": "deregistered"}

@app.get("/services")
def list_services():
    return list(registry.values())

@app.get("/services/{service_id}")
def get_service(service_id: str):
    service = registry.get(service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    return service

@app.get("/health/{service_id}")
def health_check(service_id: str):
    service = registry.get(service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    # For demo, always healthy if registered
    return {"service_id": service_id, "healthy": True}
