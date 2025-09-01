from pydantic import BaseModel
from typing import List, Optional

class ServiceRegistration(BaseModel):
    service_id: str
    host: str
    port: int
    endpoints: List[str]
    algorithms: List[str]
    tags: Optional[List[str]] = []
