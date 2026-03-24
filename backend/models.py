from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, JSON, DateTime, BigInteger, text
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import uuid
import datetime
from database import Base

class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    permissions = Column(JSONB, nullable=False, server_default='{}')

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"))

class Room(Base):
    __tablename__ = "rooms"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    icon = Column(String(50))

class DeviceType(Base):
    __tablename__ = "device_types"
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), nullable=False)
    schema = Column(JSONB, nullable=False)

class Device(Base):
    __tablename__ = "devices"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    room_id = Column(Integer, ForeignKey("rooms.id"))
    device_type_id = Column(Integer, ForeignKey("device_types.id"))
    name = Column(String(100), nullable=False)
    mqtt_topic = Column(String(255), nullable=False)
    camera_stream_url = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

class DeviceState(Base):
    __tablename__ = "device_states"
    device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"), primary_key=True)
    current_value = Column(String(50))
    attributes = Column(JSONB, nullable=False, server_default='{}')
    last_updated = Column(DateTime(timezone=True), server_default=text('CURRENT_TIMESTAMP'))

class Automation(Base):
    __tablename__ = "automations"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    trigger_device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    trigger_condition = Column(JSONB, nullable=False)
    action_device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    action_command = Column(JSONB, nullable=False)
    is_enabled = Column(Boolean, default=True)

class Schedule(Base):
    __tablename__ = "schedules"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    cron_expression = Column(String(100), nullable=False)
    action_device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    action_command = Column(JSONB, nullable=False)
    is_enabled = Column(Boolean, default=True)

class EventLog(Base):
    __tablename__ = "event_logs"
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    action = Column(String(100), nullable=False)
    value = Column(String(255))
    timestamp = Column(DateTime(timezone=True), server_default=text('CURRENT_TIMESTAMP'), index=True)

class Scene(Base):
    __tablename__ = "scenes"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    description = Column(String(255))

class SceneAction(Base):
    __tablename__ = "scene_actions"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    scene_id = Column(UUID(as_uuid=True), ForeignKey("scenes.id"))
    device_id = Column(UUID(as_uuid=True), ForeignKey("devices.id"))
    action_command = Column(JSONB, nullable=False)

