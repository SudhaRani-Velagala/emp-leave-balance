from collections.abc import AsyncGenerator
import pytest
from httpx import ASGITransport, AsyncClient
import pytest_asyncio
from app import main


@pytest_asyncio.fixture
async def async_client() -> AsyncGenerator[AsyncClient, None]:
    async with AsyncClient(
        transport=ASGITransport(app=main.app),
        base_url="http://test",
    ) as ac:
        yield ac


