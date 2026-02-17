from app.core.config import settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.pool import StaticPool
import pytest
from app.db import Base
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.dependencies.db import get_db


async_engine = create_async_engine(
    settings.TEST_DB_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)


TestAsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)


@pytest.fixture(scope='session', autouse=True)
async def prepare_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture()
async def db():
    async with TestAsyncSessionLocal() as session:
        yield session


@pytest.fixture
async def client(db):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(transport=ASGITransport(app=app), base_url='http://test') as c:
        yield c


@pytest.fixture
async def token(client):
    data = {
        "username": "ali5",
        "password": "1234"
    }
    response = await client.post("/signup", json=data)

    response = await client.post("/login", json=data)
    assert response.status_code == 200

    response_data = response.json()
    return response_data['access_token']