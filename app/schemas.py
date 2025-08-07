from pydantic import BaseModel
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class WalletRequestCreate(BaseModel):
    address: str


class WalletRequestResponse(BaseModel):
    id: int
    address: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class WalletInfo(BaseModel):
    address: str
    balance: float
    energy: int
    bandwidth: int
