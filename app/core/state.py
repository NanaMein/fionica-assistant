from passlib.context import CryptContext
from pymongo.asynchronous.mongo_client import AsyncMongoClient
from cachetools import TTLCache, LRUCache
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from redis import Redis


class ApplicationState(BaseModel):
    access_token_cache: Optional[TTLCache] = Field(default=None)
    refresh_token_cache: Optional[TTLCache] = Field(default=None)
    opaque_token_redis_client: Optional[Redis] = Field(default=None)
    pwd_context: Optional[CryptContext] = Field(default=None)
    dev_mode: Optional[bool] = Field(default=None)

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")


app_state = ApplicationState()