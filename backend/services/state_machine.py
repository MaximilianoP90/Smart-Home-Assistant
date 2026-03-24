import logging
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import models
from services.mqtt_service import mqtt_service

logger = logging.getLogger(__name__)

class StateMachine:
    async def request_state_change(self, db: AsyncSession, device_id: uuid.UUID, target_state: str, attributes: dict):
        """
        Transitions a device to TRANSITIONING state, publishes the command to MQTT,
        and logs the intent. The actual state will be finalized when MQTT acknowledges.
        """
        # Fetch device state
        result = await db.execute(select(models.DeviceState).where(models.DeviceState.device_id == device_id))
        device_state = result.scalars().first()
        
        device_result = await db.execute(select(models.Device).where(models.Device.id == device_id))
        device = device_result.scalars().first()

        if not device_state or not device:
            logger.error(f"Device or state not found for {device_id}")
            return False

        # Apply TRANSITIONING state
        logger.info(f"Setting device {device.name} to TRANSITIONING")
        device_state.current_value = "TRANSITIONING"
        # We store the intended target in attributes temporarily
        device_state.attributes = {**device_state.attributes, "pending_target": target_state, **attributes}
        
        # Log event
        log_entry = models.EventLog(device_id=device_id, action="COMMAND_ISSUED", value=target_state)
        db.add(log_entry)
        
        await db.commit()
        
        # Publish to MQTT using device's configured topic
        if device.mqtt_topic.startswith("tuya/"):
            command_topic = f"{device.mqtt_topic}/dps/20/command"
            payload = True if target_state == "ON" else False
        else:
            command_topic = f"{device.mqtt_topic}/set"
            payload = {"state": target_state, **attributes}
            
        await mqtt_service.publish(command_topic, payload)
        
        return True

    async def handle_mqtt_feedback(self, db: AsyncSession, topic: str, payload: dict):
        """
        Called by MQTT listener when a device publishes its new state.
        Finalizes the transition from TRANSITIONING to TARGET_STATE.
        """
        # tuya-mqtt publishes to tuya/<name>/dps/<id>/state or tuya/<id>/state.
        device_topic = topic
        if "/dps/" in topic:
            device_topic = topic.split("/dps/")[0]
        elif topic.endswith("/state"):
            device_topic = topic[:-6]
            
        # find device by topic
        result = await db.execute(select(models.Device).where(models.Device.mqtt_topic == device_topic))
        device = result.scalars().first()
        if not device:
            return
            
        state_result = await db.execute(select(models.DeviceState).where(models.DeviceState.device_id == device.id))
        device_state = state_result.scalars().first()
        
        if not device_state:
            return

        new_state = payload.get("state")
        if new_state:
            device_state.current_value = new_state
            
            # Remove pending_target from attributes
            attrs = {**device_state.attributes}
            attrs.pop("pending_target", None)
            
            # Merge other payload attributes
            for k, v in payload.items():
                if k != "state":
                    attrs[k] = v
            device_state.attributes = attrs
            
            # Log event
            log_entry = models.EventLog(device_id=device.id, action="STATE_CHANGED", value=new_state)
            db.add(log_entry)
            
            await db.commit()
            logger.info(f"Device {device.name} confirmed state: {new_state}")
            
            # Notify Automation Engine of State-Change Event (C)
            from services.automation_service import automation_engine
            await automation_engine.process_event('C', device.id, new_state, db)
            
            # Broadcast update to frontend via WebSockets
            from services.websocket_manager import manager
            await manager.broadcast({
                "type": "STATE_UPDATE",
                "device_id": str(device.id),
                "state": new_state,
                "attributes": attrs
            })

state_machine = StateMachine()
