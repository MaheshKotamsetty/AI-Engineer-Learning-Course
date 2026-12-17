# Request and response models validation

from pydantic import BaseModel, Field
from typing import Literal

class AgentRequest(BaseModel):
    order_id: str
    message: str = Field(min_length=1, max_length=2000, description="Message from the user")

class PurchaseOrder(BaseModel):
    order_id: str
    status: Literal["pending", "approved", "rejected"]
    supplier: str
    amount: float
    