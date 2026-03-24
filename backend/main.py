from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI(title="Smart Home Orchestrator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from routers import devices, websockets, auth, scenes
from services.mqtt_service import mqtt_service

app.include_router(devices.router)
app.include_router(websockets.router)
app.include_router(auth.router)
app.include_router(scenes.router)

@app.on_event("startup")
async def startup_event():
    await mqtt_service.connect()
    print("Backend started with MQTT")
    # Initialize MQTT client later
    print("Backend started")

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart Home Orchestrator API"}

@app.get("/health")
def get_health():
    return {"status": "ok"}
