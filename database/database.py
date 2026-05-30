import aiosqlite


DB_PATH = "data/roleplay.db"


async def create_db():

    async with aiosqlite.connect(DB_PATH) as db:

        # =========================
        # CHARACTERS
        # =========================

        await db.execute("""
        CREATE TABLE IF NOT EXISTS characters (

            user_id INTEGER PRIMARY KEY,

            name TEXT,
            universe TEXT,
            mode TEXT,

            personality TEXT,
            description TEXT,
            speech_style TEXT,

            behavior TEXT,

            fears TEXT,
            goals TEXT,

            likes TEXT,
            dislikes TEXT,

            emotional_profile TEXT,

            story TEXT,

            affection INTEGER DEFAULT 0,
            trust INTEGER DEFAULT 0,

            emotion TEXT DEFAULT 'neutral'
        )
        """)

        # =========================
        # MESSAGES
        # =========================

        await db.execute("""
        CREATE TABLE IF NOT EXISTS messages (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            role TEXT,
            content TEXT
        )
        """)

        # =========================
        # LONG MEMORY
        # =========================

        await db.execute("""
        CREATE TABLE IF NOT EXISTS memories (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            memory_text TEXT,
            importance INTEGER
        )
        """)

        await db.commit()


# ==========================================
# SAVE CHARACTER
# ==========================================

async def save_character(

    user_id,

    name,
    universe,
    mode,

    personality,
    description,
    speech_style,

    behavior,

    fears,
    goals,

    likes,
    dislikes,

    emotional_profile,

    story
):

    async with aiosqlite.connect(DB_PATH) as db:

        await db.execute("""
        INSERT OR REPLACE INTO characters (

            user_id,

            name,
            universe,
            mode,

            personality,
            description,
            speech_style,

            behavior,

            fears,
            goals,

            likes,
            dislikes,

            emotional_profile,

            story

        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (

            user_id,

            name,
            universe,
            mode,

            personality,
            description,
            speech_style,

            behavior,

            fears,
            goals,

            likes,
            dislikes,

            emotional_profile,

            story
        ))

        await db.commit()


# ==========================================
# GET CHARACTER
# ==========================================

async def get_character(user_id):

    async with aiosqlite.connect(DB_PATH) as db:

        async with db.execute("""
        SELECT *

        FROM characters
        WHERE user_id = ?
        """, (user_id,)) as cursor:

            return await cursor.fetchone()


# ==========================================
# SAVE MESSAGE
# ==========================================

async def save_message(

    user_id,
    role,
    content

):

    async with aiosqlite.connect(DB_PATH) as db:

        await db.execute("""
        INSERT INTO messages (

            user_id,
            role,
            content

        )
        VALUES (?, ?, ?)
        """, (

            user_id,
            role,
            content

        ))

        await db.commit()


# ==========================================
# GET LAST MESSAGES
# ==========================================

async def get_last_messages(

    user_id,
    limit=20

):

    async with aiosqlite.connect(DB_PATH) as db:

        async with db.execute("""
        SELECT role, content

        FROM messages
        WHERE user_id = ?

        ORDER BY id DESC
        LIMIT ?
        """, (

            user_id,
            limit

        )) as cursor:

            rows = await cursor.fetchall()

            rows.reverse()

            return rows


# ==========================================
# SAVE MEMORY
# ==========================================

async def save_memory(

    user_id,
    memory_text,
    importance=1

):

    async with aiosqlite.connect(DB_PATH) as db:

        await db.execute("""
        INSERT INTO memories (

            user_id,
            memory_text,
            importance

        )
        VALUES (?, ?, ?)
        """, (

            user_id,
            memory_text,
            importance

        ))

        await db.commit()


# ==========================================
# GET MEMORIES
# ==========================================

async def get_memories(

    user_id,
    limit=10

):

    async with aiosqlite.connect(DB_PATH) as db:

        async with db.execute("""
        SELECT memory_text

        FROM memories
        WHERE user_id = ?

        ORDER BY importance DESC
        LIMIT ?
        """, (

            user_id,
            limit

        )) as cursor:

            rows = await cursor.fetchall()

            return [row[0] for row in rows]


# ==========================================
# UPDATE AFFECTION
# ==========================================

async def update_affection(

    user_id,
    value

):

    async with aiosqlite.connect(DB_PATH) as db:

        await db.execute("""
        UPDATE characters
        SET affection = affection + ?
        WHERE user_id = ?
        """, (

            value,
            user_id

        ))

        await db.commit()


# ==========================================
# UPDATE EMOTION
# ==========================================

async def update_emotion(

    user_id,
    emotion

):

    async with aiosqlite.connect(DB_PATH) as db:

        await db.execute("""
        UPDATE characters
        SET emotion = ?
        WHERE user_id = ?
        """, (

            emotion,
            user_id

        ))

        await db.commit()
