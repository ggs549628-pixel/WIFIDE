from pydantic import BaseModel, Field
from typing import Optional

class RouterCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    address: str = Field(min_length=1, max_length=255)
    ros_version: str = "unknown"
    connection_mode: str = "wireguard"

class RouterOut(RouterCreate):
    id: int
    enabled: bool
    class Config:
        from_attributes = True

class VoucherCreate(BaseModel):
    code: str = Field(min_length=3, max_length=80)
    profile: str = "default"
    validity_minutes: int = Field(default=0, ge=0)

class VoucherOut(VoucherCreate):
    id: int
    status: str
    class Config:
        from_attributes = True

class CustomerOut(BaseModel):
    id: int
    router_id: Optional[int]
    username: str
    ip_address: Optional[str]
    mac_address: Optional[str]
    status: str
    class Config:
        from_attributes = True
