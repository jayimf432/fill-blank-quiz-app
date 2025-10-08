import json
import redis.asyncio as redis
from typing import Optional, Any
from app.core.config import settings

redis_client: Optional[redis.Redis] = None


async def get_redis() -> redis.Redis:
    """Get Redis client"""
    global redis_client
    if redis_client is None:
        redis_client = await redis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True
        )
    return redis_client


async def close_redis():
    """Close Redis connection"""
    global redis_client
    if redis_client:
        await redis_client.close()
        redis_client = None


class CacheService:
    """Redis cache service"""

    def __init__(self):
        self.ttl = settings.CACHE_TTL

    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        client = await get_redis()
        value = await client.get(key)
        if value:
            return json.loads(value)
        return None

    async def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """Set value in cache"""
        client = await get_redis()
        ttl = ttl or self.ttl
        return await client.setex(key, ttl, json.dumps(value))

    async def delete(self, key: str) -> bool:
        """Delete value from cache"""
        client = await get_redis()
        return await client.delete(key) > 0

    async def exists(self, key: str) -> bool:
        """Check if key exists"""
        client = await get_redis()
        return await client.exists(key) > 0


cache = CacheService()
