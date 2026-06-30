from cachetools import TTLCache
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from redis import Redis


class ApplicationState(BaseModel):
    access_token_cache: Optional[TTLCache] = Field(default=None)
    refresh_token_cache: Optional[TTLCache] = Field(default=None)
    opaque_token_redis_client: Optional[Redis] = Field(default=None)

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")


app_state = ApplicationState()