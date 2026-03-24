import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from urllib.parse import urlparse

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://smart_home_user:smart_home_password@localhost:5432/smart_home")

# Create the async engine
engine = create_async_engine(DATABASE_URL, echo=False)

# Create an async session maker
AsyncSessionLocal = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

# Base class for the declarative models
Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
