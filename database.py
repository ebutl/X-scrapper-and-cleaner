# X CXS — SQLite state (config, sessions, activity)
import aiosqlite
from datetime import datetime
from config import DB_PATH


class DB:
    def __init__(self, path=DB_PATH):
        self.path = path

    async def init(self):
        async with aiosqlite.connect(self.path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS config (
                    key TEXT PRIMARY KEY,
                    value TEXT
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS user_sessions (
                    user_id INTEGER PRIMARY KEY,
                    phone TEXT,
                    session_string TEXT,
                    first_name TEXT,
                    username TEXT,
                    created_at TEXT,
                    last_used TEXT
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS activity (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    username TEXT,
                    action TEXT,
                    details TEXT,
                    timestamp TEXT
                )
            """)
            await db.commit()

    # --- config ---
    async def set(self, key, value):
        async with aiosqlite.connect(self.path) as db:
            await db.execute(
                "INSERT INTO config(key, value) VALUES(?, ?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (key, str(value)),
            )
            await db.commit()

    async def get(self, key, default=None):
        async with aiosqlite.connect(self.path) as db:
            async with db.execute(
                "SELECT value FROM config WHERE key=?", (key,)
            ) as cur:
                row = await cur.fetchone()
                return row[0] if row else default

    async def all_config(self):
        async with aiosqlite.connect(self.path) as db:
            async with db.execute("SELECT key, value FROM config") as cur:
                return {k: v for k, v in await cur.fetchall()}

    # --- user sessions ---
    async def save_session(self, user_id, phone, session_string,
                           first_name="", username=""):
        now = datetime.utcnow().isoformat()
        async with aiosqlite.connect(self.path) as db:
            await db.execute(
                "INSERT INTO user_sessions(user_id, phone, session_string, "
                "first_name, username, created_at, last_used) "
                "VALUES(?,?,?,?,?,?,?) "
                "ON CONFLICT(user_id) DO UPDATE SET "
                "phone=excluded.phone, session_string=excluded.session_string, "
                "first_name=excluded.first_name, username=excluded.username, "
                "last_used=excluded.last_used",
                (user_id, phone, session_string, first_name, username, now, now),
            )
            await db.commit()

    async def get_session(self, user_id):
        async with aiosqlite.connect(self.path) as db:
            async with db.execute(
                "SELECT phone, session_string, first_name, username, "
                "created_at, last_used FROM user_sessions WHERE user_id=?",
                (user_id,),
            ) as cur:
                return await cur.fetchone()

    async def list_sessions(self):
        async with aiosqlite.connect(self.path) as db:
            async with db.execute(
                "SELECT user_id, phone, first_name, username, "
                "created_at, last_used FROM user_sessions "
                "ORDER BY last_used DESC"
            ) as cur:
                return await cur.fetchall()

    async def delete_session(self, user_id):
        async with aiosqlite.connect(self.path) as db:
            await db.execute(
                "DELETE FROM user_sessions WHERE user_id=?", (user_id,)
            )
            await db.commit()

    # --- activity log ---
    async def log(self, user_id, username, action, details=""):
        async with aiosqlite.connect(self.path) as db:
            await db.execute(
                "INSERT INTO activity(user_id, username, action, details, "
                "timestamp) VALUES(?,?,?,?,?)",
                (user_id, username, action, details,
                 datetime.utcnow().isoformat()),
            )
            await db.commit()

    async def recent_activity(self, limit=25):
        async with aiosqlite.connect(self.path) as db:
            async with db.execute(
                "SELECT user_id, username, action, details, timestamp "
                "FROM activity ORDER BY id DESC LIMIT ?", (limit,)
            ) as cur:
                return await cur.fetchall()


db = DB()
