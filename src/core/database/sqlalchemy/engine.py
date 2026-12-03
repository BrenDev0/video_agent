from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from src.core.settings import settings

async_engine = create_async_engine(
    url=settings.DATABASE_URL
)

session_maker = async_sessionmaker(
    async_engine,
    expire_on_commit=False
)

