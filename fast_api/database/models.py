from sqlalchemy import BigInteger, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine, AsyncSession
import os
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("BD")


engine = create_async_engine(url=url, pool_recycle=280, pool_pre_ping=True, pool_size=2, max_overflow=1)

async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(AsyncAttrs, DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    TG_id = mapped_column(BigInteger)
    uuid: Mapped[str] = mapped_column(String)
    hwid: Mapped[str] = mapped_column(String)

    def __repr__(self):
        return f"User(id={self.id}, TG_id={self.TG_id}, HWID={self.hwid})"


class Admins(Base):
    __tablename__ = "admins"

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id = mapped_column(BigInteger)

    def __repr__(self) -> str:
        return f"Admins(id={self.id}, tg_id={self.tg_id})"


async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
