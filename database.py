
import aiosqlite
import random

from config import DB_PATH


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS games (
                chat_id INTEGER PRIMARY KEY,
                active INTEGER NOT NULL DEFAULT 0,
                session_code TEXT UNIQUE,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS used_tasks (
                chat_id INTEGER NOT NULL,
                task_type TEXT NOT NULL,
                task_id INTEGER NOT NULL,
                PRIMARY KEY (chat_id, task_type, task_id)
            )
        """)
        await db.commit()


async def create_game(chat_id: int):
    code = str(random.randint(100000, 999999))

    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT OR REPLACE INTO games
            (chat_id, active, session_code)
            VALUES (?, 0, ?)
        """, (chat_id, code))

        await db.execute(
            "DELETE FROM used_tasks WHERE chat_id = ?",
            (chat_id,)
        )
        await db.commit()

    return code


async def start_game(chat_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE games SET active = 1 WHERE chat_id = ?",
            (chat_id,)
        )
        await db.commit()


async def stop_game(chat_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE games SET active = 0 WHERE chat_id = ?",
            (chat_id,)
        )
        await db.commit()


async def get_game_by_code(code: str):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            """
            SELECT chat_id, active
            FROM games
            WHERE session_code = ?
            """,
            (code,)
        )
        return await cursor.fetchone()


async def get_used_tasks(chat_id: int, task_type: str):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            """
            SELECT task_id FROM used_tasks
            WHERE chat_id = ? AND task_type = ?
            """,
            (chat_id, task_type)
        )
        rows = await cursor.fetchall()
        return {row[0] for row in rows}


async def mark_task_used(chat_id: int, task_type: str, task_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """
            INSERT OR IGNORE INTO used_tasks
            (chat_id, task_type, task_id)
            VALUES (?, ?, ?)
            """,
            (chat_id, task_type, task_id)
        )
        await db.commit()
