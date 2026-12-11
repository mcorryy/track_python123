import redis


class RedisSessionStore:
    def __init__(self, host: str, port: int) -> None:
        self.client = redis.Redis(host=host, port=port, decode_responses=True)

    def set_session(self, token: str, user_id: str, ttl_seconds: int = 3600) -> None:
        self.client.setex(token, ttl_seconds, user_id)

    def get_session(self, token: str) -> str | None:
        val = self.client.get(token)
        return str(val) if val is not None else None

    def delete_session(self, token: str) -> None:
        self.client.delete(token)
