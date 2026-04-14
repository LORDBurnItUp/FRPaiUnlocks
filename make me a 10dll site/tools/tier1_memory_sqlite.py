import sqlite3
import datetime
import os

DB_PATH = os.getenv("GRAVITY_CLAW_DB_PATH", "gravity-claw.db")

def init_db(run_schema=False):
    """Initializes the Tier 1 SQLite memory layer and executes graceful failure routing."""
    try:
        conn = sqlite3.connect(DB_PATH)
        if run_schema:
            cur = conn.cursor()
            # Platform Bots tracking
            cur.execute('''CREATE TABLE IF NOT EXISTS bots
                           (id TEXT PRIMARY KEY, 
                            name TEXT, 
                            platform TEXT, 
                            status TEXT, 
                            location TEXT,
                            path TEXT,
                            created_at TEXT)''')

            # Core user facts
            cur.execute('''CREATE TABLE IF NOT EXISTS core_memory
                           (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            fact TEXT, 
                            timestamp TEXT)''')
                            
            # Conversation history
            cur.execute('''CREATE TABLE IF NOT EXISTS messages
                           (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            bot_id TEXT,
                            role TEXT, 
                            content TEXT, 
                            timestamp TEXT,
                            FOREIGN KEY(bot_id) REFERENCES bots(id))''')
                            
            # Conversation summaries for context saving
            cur.execute('''CREATE TABLE IF NOT EXISTS summaries
                           (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            summary TEXT, 
                            timestamp TEXT)''')
                            
            # Tier 4: Relational Entity Graph
            cur.execute('''CREATE TABLE IF NOT EXISTS entities
                           (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            name TEXT UNIQUE, 
                            type TEXT, 
                            description TEXT,
                            timestamp TEXT)''')

            cur.execute('''CREATE TABLE IF NOT EXISTS relations
                           (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            source_id INTEGER, 
                            target_id INTEGER, 
                            relation_type TEXT, 
                            strength REAL,
                            timestamp TEXT,
                            FOREIGN KEY(source_id) REFERENCES entities(id),
                            FOREIGN KEY(target_id) REFERENCES entities(id))''')

            conn.commit()
        return conn
    except Exception as e:
        print(f"[FATAL] Tier 1 SQLite Failed. Error: {str(e)}")
        # Allow the mobile loop to continue even if local persistence is temporarily interrupted
        return None

def remember_fact(fact: str) -> dict:
    """Atomic tool: Saves unstructured user info into core_memory."""
    conn = init_db()
    if not conn:
        return {"status": "error", "message": "Tier 1 Offline"}
        
    try:
        cur = conn.cursor()
        now = datetime.datetime.now().isoformat()
        cur.execute("INSERT INTO core_memory (fact, timestamp) VALUES (?, ?)", (fact, now))
        conn.commit()
    finally:
        conn.close()
        
    return {"status": "success", "fact": fact}

def save_message(role: str, content: str) -> dict:
    """Atomic tool: Saves conversation message to Tier 1."""
    conn = init_db()
    if not conn:
         return {"status": "error", "message": "Tier 1 Offline"}
         
    try:
        cur = conn.cursor()
        now = datetime.datetime.now().isoformat()
        cur.execute("INSERT INTO messages (role, content, timestamp) VALUES (?, ?, ?)", (role, content, now))
        conn.commit()
        
        # Trigger Compaction Check (over 30 messages)
        cur.execute("SELECT COUNT(*) FROM messages")
        count = cur.fetchone()[0]
        if count > 30:
            return {"status": "success", "message": "Saved", "trigger_compaction": True}
    finally:
        conn.close()
        
    return {"status": "success", "message": "Saved", "trigger_compaction": False}

if __name__ == "__main__":
    init_db()
    print("Tier 1 Memory Layer setup complete.")
