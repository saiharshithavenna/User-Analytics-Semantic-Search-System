from pydantic import BaseModel
from typing import Optional, Dict


class EventRequest(BaseModel):
    userId: str
    event: str
    metadata: Optional[Dict] = {}
    timestamp: Optional[str] = None