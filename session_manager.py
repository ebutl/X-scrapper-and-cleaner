# X CXS — per-user Pyrogram client management
import asyncio
import logging
from pyrogram import Client
from config import API_ID, API_HASH, SESSION_DIR

logger = logging.getLogger(__name__)


class SessionManager:
    def __init__(self):
        self._clients: dict[int, Client] = {}
        self._locks: dict[int, asyncio.Lock] = {}

    def _lock(self, user_id):
        if user_id not in self._locks:
            self._locks[user_id] = asyncio.Lock()
        return self._locks[user_id]

    async def get(self, user_id, session_string):
        """Return a connected client for this user, or None on failure."""
        async with self._lock(user_id):
            if user_id in self._clients:
                c = self._clients[user_id]
                if c.is_connected:
                    return c
                try:
                    await c.connect()
                    return c
                except Exception as e:
                    logger.error(f"reconnect failed for {user_id}: {e}")
                    self._clients.pop(user_id, None)

            client = Client(
                name=f"user_{user_id}",
                api_id=API_ID,
                api_hash=API_HASH,
                session_string=session_string,
                workdir=SESSION_DIR,
                in_memory=True,
            )
            try:
                await client.connect()
                self._clients[user_id] = client
                return client
            except Exception as e:
                logger.error(f"connect failed for {user_id}: {e}")
                return None

    async def drop(self, user_id):
        async with self._lock(user_id):
            c = self._clients.pop(user_id, None)
            if c:
                try:
                    await c.disconnect()
                except Exception:
                    pass

    async def drop_all(self):
        for uid in list(self._clients.keys()):
            await self.drop(uid)


session_manager = SessionManager()
