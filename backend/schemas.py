from pydantic import BaseModel, UUID4, Json
from typing import Optional, Dict, Any, List
from datetime import datetime

class RoleBase(BaseModel):
    name: str
    permissions: Dict[str, Any]

class Role(RoleBase):
    id: int
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str
    role_id: Optional[int] = None

class User(UserBase):
    id: UUID4
    role_id: Optional[int]

    class Config:
        from_attributes = True

class DeviceBase(BaseModel):
    name: str
    mqtt_topic: str
    camera_stream_url: Optional[str] = None
    is_active: bool = True
    room_id: Optional[int] = None
    device_type_id: Optional[int] = None

class DeviceCreate(DeviceBase):
    pass

class TuyaDeviceCreate(DeviceCreate):
    tuya_id: str
    tuya_key: str
    tuya_ip: str
    tuya_version: str = "3.3"

class Device(DeviceBase):
    id: UUID4

    class Config:
        from_attributes = True

class DeviceStateBase(BaseModel):
    device_id: UUID4
    current_value: Optional[str] = None
    attributes: Dict[str, Any]

class DeviceState(DeviceStateBase):
    last_updated: datetime

    class Config:
        from_attributes = True
