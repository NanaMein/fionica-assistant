from datetime import timedelta
from passlib.context import CryptContext
from fastapi import FastAPI
from cachetools import TTLCache
from contextlib import asynccontextmanager
from redis import Redis
from app.core.state import app_state
from asyncio import to_thread, gather
from dotenv import load_dotenv
import os

load_dotenv()



@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        _7_days = timedelta(hours=1).total_seconds()
        _5_mins = timedelta(minutes=5).total_seconds()

        app_state.access_token_cache = TTLCache(maxsize=100, ttl=_5_mins)
        app_state.refresh_token_cache = TTLCache(maxsize=100, ttl=_7_days)

        app_state.opaque_token_redis_client = Redis(host='127.0.0.1', port=6379, db=0, decode_responses=True)

        app_state.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)

        def dev_mode():
            _dev_mode = os.getenv("IS_IN_DEVELOPMENT")
            if _dev_mode is None:
                return True
            elif _dev_mode.lower() == "true":
                return True
            elif _dev_mode.lower() == "false":
                return False
            return True

        app_state.dev_mode = dev_mode()

        yield app

    finally:
        await gather(
            to_thread(app_state.access_token_cache.clear),
            to_thread(app_state.refresh_token_cache.clear),
            to_thread(app_state.opaque_token_redis_client.close),
        )
        # await to_thread(app_state.access_token_cache.clear)
        # await to_thread(app_state.refresh_token_cache.clear)
        # await to_thread(app_state.opaque_token_redis_client.close)

