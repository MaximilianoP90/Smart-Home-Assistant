from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
import os
import json

import models
import schemas
from database import get_db

router = APIRouter(prefix="/devices", tags=["devices"])

@router.get("/", response_model=List[schemas.Device])
async def read_devices(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Device).offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=schemas.Device)
async def create_device(device: schemas.DeviceCreate, db: AsyncSession = Depends(get_db)):
    db_device = models.Device(**device.model_dump())
    db.add(db_device)
    await db.commit()
    await db.refresh(db_device)

    # Initialize device state
    initial_state = models.DeviceState(device_id=db_device.id, current_value="OFF", attributes={})
    db.add(initial_state)
    await db.commit()

    return db_device

@router.post("/tuya", response_model=schemas.Device)
async def create_tuya_device(tuya_device: schemas.TuyaDeviceCreate, db: AsyncSession = Depends(get_db)):
    # 1. Update tuya-mqtt/devices.conf
    # The backend is in 'backend' dir, tuya-mqtt is in '../tuya-mqtt'
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    devices_conf_path = os.path.join(base_dir, "tuya-mqtt", "devices.conf")
    
    tuya_config = []
    if os.path.exists(devices_conf_path):
        try:
            with open(devices_conf_path, "r") as f:
                tuya_config = json.load(f)
        except json.JSONDecodeError:
            pass # File might be empty or invalid

    # Check if device already exists in config
    if not any(d.get("id") == tuya_device.tuya_id for d in tuya_config):
        tuya_config.append({
            "name": tuya_device.name,
            "id": tuya_device.tuya_id,
            "key": tuya_device.tuya_key,
            "ip": tuya_device.tuya_ip,
            "version": tuya_device.tuya_version
        })
        
        with open(devices_conf_path, "w") as f:
            json.dump(tuya_config, f, indent=2)

    # 2. Save device in the database
    # For Tuya devices handled via tuya-mqtt, the topic is typically tuya/<device_id> or tuya/<device_name>
    # The tuya-mqtt docker service defaults to prefix 'tuya/' and then the device id/name based on config.
    # Actually tuya-mqtt docs: topics are tuya/<device_id>/...
    # We will just map it to what the user provided or default to 'tuya/{tuya_id}'
    device_data = tuya_device.model_dump(exclude={"tuya_id", "tuya_key", "tuya_ip", "tuya_version"})
    if not device_data.get("mqtt_topic"):
        # tuya-mqtt by default uses tuya/<device_name_lowercase_and_underscored>
        safe_name = tuya_device.name.lower().replace(" ", "_")
        device_data["mqtt_topic"] = f"tuya/{safe_name}"

    db_device = models.Device(**device_data)
    db.add(db_device)
    await db.commit()
    await db.refresh(db_device)

    # Initialize device state
    initial_state = models.DeviceState(device_id=db_device.id, current_value="OFF", attributes={})
    db.add(initial_state)
    await db.commit()
    
    # Note: user will need to restart tuya-mqtt service for changes to take effect.
    return db_device

from pydantic import BaseModel
class CommandRequest(BaseModel):
    state: str
    attributes: dict = {}

@router.post("/{device_id}/command")
async def issue_command(device_id: str, command: CommandRequest, db: AsyncSession = Depends(get_db)):
    from services.state_machine import state_machine
    from uuid import UUID
    
    success = await state_machine.request_state_change(db, UUID(device_id), command.state, command.attributes)
    if not success:
        raise HTTPException(status_code=404, detail="Device not found")
    return {"status": "Command sent"}
