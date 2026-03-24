import asyncio
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from database import AsyncSessionLocal, engine
from models import User, Role, Base
from services.auth_service import auth_service

async def init_db():
    async with engine.begin() as conn:
        # Create all tables if they don't exist
        await conn.run_sync(Base.metadata.create_all)

from sqlalchemy.future import select

async def create_admin():
    await init_db()
    async with AsyncSessionLocal() as db:
        try:
            result = await db.execute(select(Role).where(Role.name == "admin"))
            admin_role = result.scalars().first()
            
            if not admin_role:
                admin_role = Role(name="admin", permissions={"all": True})
                db.add(admin_role)
                await db.flush()
                await db.commit()
            
            hashed_pwd = auth_service.get_password_hash("admin123")
            admin_user = User(
                username="admin",
                password_hash=hashed_pwd,
                role_id=admin_role.id
            )
            db.add(admin_user)
            await db.commit()
            print("Successfully created user 'admin' with password 'admin123'")
        except Exception as e:
            print(f"Error or user already exists: {e}")
            await db.rollback()

if __name__ == "__main__":
    asyncio.run(create_admin())
