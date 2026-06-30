from datetime import timedelta

from fastapi import FastAPI
from cachetools import TTLCache
from contextlib import asynccontextmanager
from redis import Redis
from app.core.state import app_state
from asyncio import to_thread, gather



@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        _7_days = timedelta(hours=1).total_seconds()
        _5_mins = timedelta(minutes=5).total_seconds()

        app_state.access_token_cache = TTLCache(maxsize=100, ttl=_5_mins)
        app_state.refresh_token_cache = TTLCache(maxsize=100, ttl=_7_days)

        app_state.opaque_token_redis_client = Redis(host='127.0.0.1', port=6379, db=0, decode_responses=True)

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

