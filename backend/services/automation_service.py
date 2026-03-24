import logging
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import models

logger = logging.getLogger(__name__)

class AutomationEngine:
    async def process_event(self, event_type: str, source_id: uuid.UUID, value: str, db: AsyncSession):
        """
        Evaluates automation rules triggered by an event.
        Events: S (Sensor), U (UI Manual), T (Time/Cron), C (State-Change)
        """
        logger.info(f"Evaluating automations for Event {event_type} from {source_id} with value {value}")
        
        # Find all active automations where trigger_device_id matches source_id
        # In a real engine, trigger_condition might be a JSON rule we eval against `value`
        result = await db.execute(
            select(models.Automation)
            .where(models.Automation.is_enabled == True)
            .where(models.Automation.trigger_device_id == source_id)
        )
        automations = result.scalars().all()
        
        from services.state_machine import state_machine

        for rule in automations:
            # Basic naive condition evaluation
            condition = rule.trigger_condition.get("state")
            if condition and condition == value:
                logger.info(f"Triggering automation: {rule.name}")
                
                # Execute action
                target_state = rule.action_command.get("state", "ON")
                action_attrs = rule.action_command.get("attributes", {})
                
                await state_machine.request_state_change(
                    db=db, 
                    device_id=rule.action_device_id, 
                    target_state=target_state, 
                    attributes=action_attrs
                )

    async def execute_scene(self, scene_id: uuid.UUID, db: AsyncSession):
        """
        Executes a composite 'Dance' by pulling all target actions mapped to a Scene.
        Fires state changes concurrently.
        """
        logger.info(f"Executing Scene: {scene_id}")
        result = await db.execute(
            select(models.SceneAction)
            .where(models.SceneAction.scene_id == scene_id)
        )
        actions = result.scalars().all()

        from services.state_machine import state_machine
        import asyncio
        
        # Fire independently but wait for all transitions to begin
        tasks = []
        for action in actions:
            target_state = action.action_command.get("state", "ON")
            attrs = action.action_command.get("attributes", {})
            tasks.append(
                state_machine.request_state_change(
                    db=db,
                    device_id=action.device_id,
                    target_state=target_state,
                    attributes=attrs
                )
            )
        
        await asyncio.gather(*tasks)

automation_engine = AutomationEngine()
