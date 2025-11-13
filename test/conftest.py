import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest_asyncio
import mongomock
from httpx import AsyncClient, ASGITransport
from mongoengine import connect, disconnect, get_db
from app import app
import uuid
from asgi_lifespan import LifespanManager

@pytest_asyncio.fixture(scope='module', autouse=True)
async def async_client():
    db_name = f'test_{str(uuid.uuid4())[:8]}'
    connect(db=db_name, host = 'localhost', port = 27017, alias='test')
    async with LifespanManager(app):
        async with AsyncClient(transport=ASGITransport(app = app), base_url='http://testserver') as ac:
            yield ac
        
    disconnect(alias='test')