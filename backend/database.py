import sqlite3

# ==========================
# CONNECT DATABASE
# ==========================

conn = sqlite3.connect(
    "vyro_memory.db"
)

cursor = conn.cursor()

# ==========================
# CREATE MEMORY TABLE
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    key TEXT UNIQUE,

    value TEXT
)
""")

conn.commit()

# ==========================
# SAVE MEMORY
# ==========================

def save_memory(key, value):

    cursor.execute("""
    INSERT OR REPLACE INTO memory
    (key, value)

    VALUES (?, ?)
    """, (key, value))

    conn.commit()

# ==========================
# GET MEMORY
# ==========================

def get_memory(key):

    cursor.execute("""
    SELECT value FROM memory
    WHERE key = ?
    """, (key,))

    result = cursor.fetchone()

    if result:

        return result[0]

    return None