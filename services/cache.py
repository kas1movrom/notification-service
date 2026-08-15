import redis
from config import settings


class CacheService:
    def __init__(self):
        self.client = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            db=settings.redis_db,
            decode_responses=True,
        )

    def get(self, key: str) -> str | None:
        return self.client.get(key)

    def set(self, key: str, value: str, ttl: int | None = None) -> bool:
        return self.client.set(name=key, value=value, ex=ttl)

    def delete(self, key: str) -> bool:
        return bool(self.client.delete(key))


cache_service = CacheService()
