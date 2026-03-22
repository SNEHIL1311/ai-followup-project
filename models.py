from pydantic import BaseModel
from datetime import datetime

class Lead(BaseModel):
    name: str
    phone: str
    query: str
    created_at: datetime
    last_followup: datetime = None