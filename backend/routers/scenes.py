from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import models
from database import get_db
import pydantic
import uuid

router = APIRouter(prefix="/scenes", tags=["scenes"])

class SceneCreate(pydantic.BaseModel):
    name: str
    description: str

class SceneActionCreate(pydantic.BaseModel):
    device_id: str
    action_command: dict

@router.post("/", response_model=None)
async def create_scene(scene: SceneCreate, db: AsyncSession = Depends(get_db)):
    db_scene = models.Scene(**scene.dict())
    db.add(db_scene)
    await db.commit()
    await db.refresh(db_scene)
    return db_scene

@router.get("/", response_model=None)
async def get_scenes(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Scene))
    return result.scalars().all()

@router.post("/{scene_id}/actions", response_model=None)
async def add_scene_action(scene_id: str, action: SceneActionCreate, db: AsyncSession = Depends(get_db)):
    db_action = models.SceneAction(
        scene_id=uuid.UUID(scene_id),
        device_id=uuid.UUID(action.device_id),
        action_command=action.action_command
    )
    db.add(db_action)
    await db.commit()
    return {"status": "Action mapped to scene"}

@router.post("/{scene_id}/trigger", response_model=None)
async def trigger_scene(scene_id: str, db: AsyncSession = Depends(get_db)):
    from services.automation_service import automation_engine
    await automation_engine.execute_scene(uuid.UUID(scene_id), db)
    return {"status": "Scene triggered"}
