"""
Kings Driven — Mission Control Dashboard API v2
Full-featured backend: Notes, API Keys, Service Tests, Chat, Terminal, Telegram
Self-healing • Auto-starts • Real endpoints only
"""
import os, sys, json, gzip, sqlite3, datetime, subprocess, threading, traceback, time
from pathlib import Path
from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="dashboard")
CORS(app)

DB_PATH    = os.getenv("GRAVITY_CLAW_DB_PATH", "gravity-claw.db")
ARCHIVE_DIR = ".tmp/archive"
LOG_FILE   = "agent_progress.log"

# ─────────────────────────── SELF-HEAL ───────────────────────────────────────
def ensure_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS bots (id TEXT PRIMARY KEY, name TEXT, platform TEXT, status TEXT, location TEXT, path TEXT, created_at TEXT);
            CREATE TABLE IF NOT EXISTS core_memory (id INTEGER PRIMARY KEY AUTOINCREMENT, fact TEXT, timestamp TEXT);
            CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, bot_id TEXT, role TEXT, content TEXT, timestamp TEXT);
            CREATE TABLE IF NOT EXISTS summaries (id INTEGER PRIMARY KEY AUTOINCREMENT, summary TEXT, timestamp TEXT);
            CREATE TABLE IF NOT EXISTS entities (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE, type TEXT, description TEXT, timestamp TEXT);
            CREATE TABLE IF NOT EXISTS relations (id INTEGER PRIMARY KEY AUTOINCREMENT, source_id INTEGER, target_id INTEGER, relation_type TEXT, strength REAL, timestamp TEXT);
            CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, content TEXT, color TEXT DEFAULT '#7c3aed', pinned INTEGER DEFAULT 0, created_at TEXT, updated_at TEXT);
            CREATE TABLE IF NOT EXISTS chat_history (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT, content TEXT, model TEXT, timestamp TEXT);
            CREATE TABLE IF NOT EXISTS terminal_history (id INTEGER PRIMARY KEY AUTOINCREMENT, command TEXT, output TEXT, exit_code INTEGER, timestamp TEXT);
        """)
        conn.commit()
        conn.close()
        print("[SELF-HEAL] DB schema verified.")
    except Exception as e:
        print(f"[SELF-HEAL] DB error: {e}")

def db():
    try:
        c = sqlite3.connect(DB_PATH)
        c.row_factory = sqlite3.Row
        return c
    except: return None

def q(sql, params=(), one=False):
    c = db()
    if not c: return [] if not one else None
    try:
        cur = c.cursor(); cur.execute(sql, params)
        return dict(cur.fetchone()) if one else [dict(r) for r in cur.fetchall()]
    except Exception as e:
        print(f"[DB] {e}"); return [] if not one else None
    finally: c.close()

def qw(sql, params=()):
    c = db()
    if not c: return False
    try:
        c.execute(sql, params); c.commit(); return c.lastrowid if "INSERT" in sql.upper() else True
    except Exception as e:
        print(f"[DBW] {e}"); return False
    finally: c.close()

def mask(key):
    if not key or len(key) < 8: return "••••••••"
    return key[:6] + "••••••••••••" + key[-4:]

def log_tail(n=120):
    try:
        if not os.path.exists(LOG_FILE): return []
        with open(LOG_FILE, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
        return [l.rstrip() for l in lines[-n:]]
    except: return []

# ─────────────────────────── STATIC ──────────────────────────────────────────
@app.route("/")
def index(): return send_from_directory("dashboard","index.html")

# ─────────────────────────── HEALTH ──────────────────────────────────────────
@app.route("/api/health")
def health():
    return jsonify({"status":"online","ts":datetime.datetime.now().isoformat(),"db":os.path.exists(DB_PATH)})

# ─────────────────────────── STATS ───────────────────────────────────────────
@app.route("/api/stats")
def api_stats():
    def cnt(table): return (q(f"SELECT COUNT(*) as c FROM {table}") or [{"c":0}])[0]["c"]
    log_lines = log_tail(500)
    cycles = sum(1 for l in log_lines if "CYCLE" in l and "ACTIVE" in l)
    archives = len([f for f in os.listdir(ARCHIVE_DIR) if f.endswith(".gz")]) if os.path.exists(ARCHIVE_DIR) else 0
    return jsonify({
        "messages_logged": cnt("messages"),
        "memory_facts":    cnt("core_memory"),
        "entities_mapped": cnt("entities"),
        "relations":       cnt("relations"),
        "active_bots":     cnt("bots"),
        "cycles_executed": cycles,
        "cold_archives":   archives,
        "notes_count":     cnt("notes"),
        "agent_status":    "RUNNING" if cycles > 0 else "IDLE",
        "uptime":          datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })

# ─────────────────────────── MEMORY ENDPOINTS ────────────────────────────────
@app.route("/api/messages")
def api_messages():
    return jsonify(q("SELECT role,content,timestamp FROM messages ORDER BY id DESC LIMIT 60"))

@app.route("/api/memory")
def api_memory():
    return jsonify(q("SELECT fact,timestamp FROM core_memory ORDER BY id DESC LIMIT 60"))

@app.route("/api/entities")
def api_entities():
    return jsonify(q("SELECT id,name,type,description,timestamp FROM entities ORDER BY id DESC LIMIT 100"))

@app.route("/api/relations")
def api_relations():
    return jsonify(q("""
        SELECT e1.name AS source, e2.name AS target, r.relation_type, r.strength, r.timestamp
        FROM relations r
        JOIN entities e1 ON r.source_id=e1.id JOIN entities e2 ON r.target_id=e2.id
        ORDER BY r.id DESC LIMIT 100"""))

@app.route("/api/bots")
def api_bots():
    return jsonify(q("SELECT * FROM bots ORDER BY created_at DESC"))

@app.route("/api/blueprints")
def api_blueprints():
    return jsonify(q("SELECT fact,timestamp FROM core_memory WHERE fact LIKE '%Blueprint%' ORDER BY id DESC LIMIT 20"))

@app.route("/api/archives")
def api_archives():
    try:
        if not os.path.exists(ARCHIVE_DIR): return jsonify([])
        files = sorted([f for f in os.listdir(ARCHIVE_DIR) if f.endswith(".gz")], reverse=True)[:10]
        out = []
        for fn in files:
            try:
                with gzip.open(os.path.join(ARCHIVE_DIR, fn)) as f:
                    out.append({"file": fn, "data": json.loads(f.read())})
            except: out.append({"file": fn, "data": {}})
        return jsonify(out)
    except Exception as e: return jsonify({"error":str(e)}),500

@app.route("/api/logs")
def api_logs():
    return jsonify({"lines": log_tail(120)})

# ─────────────────────────── NOTES ───────────────────────────────────────────
@app.route("/api/notes", methods=["GET"])
def notes_list():
    return jsonify(q("SELECT * FROM notes ORDER BY pinned DESC, updated_at DESC"))

@app.route("/api/notes", methods=["POST"])
def notes_create():
    d = request.json or {}
    title   = d.get("title","Untitled").strip() or "Untitled"
    content = d.get("content","")
    color   = d.get("color","#7c3aed")
    now     = datetime.datetime.now().isoformat()
    rid     = qw("INSERT INTO notes(title,content,color,pinned,created_at,updated_at) VALUES(?,?,?,0,?,?)",
                 (title,content,color,now,now))
    return jsonify({"id":rid,"title":title,"content":content,"color":color,"created_at":now}), 201

@app.route("/api/notes/<int:nid>", methods=["PUT"])
def notes_update(nid):
    d = request.json or {}
    now = datetime.datetime.now().isoformat()
    fields, vals = [], []
    for col in ("title","content","color","pinned"):
        if col in d: fields.append(f"{col}=?"); vals.append(d[col])
    fields.append("updated_at=?"); vals.append(now); vals.append(nid)
    if fields: qw(f"UPDATE notes SET {','.join(fields)} WHERE id=?", vals)
    return jsonify(q("SELECT * FROM notes WHERE id=?", (nid,), one=True))

@app.route("/api/notes/<int:nid>", methods=["DELETE"])
def notes_delete(nid):
    qw("DELETE FROM notes WHERE id=?", (nid,))
    return jsonify({"deleted": nid})

# ─────────────────────────── API KEYS (read .env, masked) ────────────────────
KEY_CATALOG = {
    "OpenAI":      ("OPENAI_API_KEY",      "openai.com"),
    "Anthropic":   ("ANTHROPIC_API_KEY",   "anthropic.com"),
    "Groq":        ("GROQ_API_KEY",        "api.groq.com"),
    "Google AI":   ("GOOGLE_API_KEY",      "googleapis.com"),
    "OpenRouter":  ("OPENROUTER_API_KEY",  "openrouter.ai"),
    "Venice":      ("VENICE_API_KEY",      "venice.ai"),
    "HuggingFace": ("HUGGINGFACE_TOKEN",   "huggingface.co"),
    "Pinecone":    ("PINECONE_API_KEY",    "pinecone.io"),
    "Supabase":    ("SUPABASE_URL",        "supabase.co"),
    "Telegram":    ("TELEGRAM_BOT_TOKEN",  "t.me"),
    "Stripe":      ("STRIPE_SECRET_KEY",   "stripe.com"),
    "Brave":       ("BRAVE_API_KEY",       "brave.com"),
    "Firecrawl":   ("FIRECRAWL_API_KEY",   "firecrawl.dev"),
    "Vercel":      ("VERCEL_API_KEY",      "vercel.com"),
    "ElevenLabs":  ("ELEVENLABS_API_KEY",  "elevenlabs.io"),
    "GitHub":      ("GITHUB_TOKEN",        "github.com"),
    "Slack":       ("SLACK_BOT_TOKEN",     "slack.com"),
}

@app.route("/api/keys")
def api_keys():
    out = []
    for name, (env_key, domain) in KEY_CATALOG.items():
        val = os.getenv(env_key,"")
        out.append({
            "name":   name,
            "env":    env_key,
            "domain": domain,
            "set":    bool(val),
            "masked": mask(val) if val else "NOT SET",
        })
    return jsonify(out)

# ─────────────────────────── SERVICE CONNECTION TESTS ────────────────────────
import requests as req_lib

@app.route("/api/services/test/<service>", methods=["POST"])
def test_service(service):
    svc = service.lower()
    try:
        if svc == "openai":
            key = os.getenv("OPENAI_API_KEY","")
            if not key: return jsonify({"ok":False,"msg":"No API key"})
            r = req_lib.get("https://api.openai.com/v1/models",
                            headers={"Authorization":f"Bearer {key}"}, timeout=8)
            return jsonify({"ok": r.status_code==200, "msg": f"HTTP {r.status_code}"})

        elif svc == "groq":
            key = os.getenv("GROQ_API_KEY","")
            if not key: return jsonify({"ok":False,"msg":"No API key"})
            r = req_lib.get("https://api.groq.com/openai/v1/models",
                            headers={"Authorization":f"Bearer {key}"}, timeout=8)
            return jsonify({"ok": r.status_code==200, "msg": f"HTTP {r.status_code}"})

        elif svc == "anthropic":
            key = os.getenv("ANTHROPIC_API_KEY","")
            if not key: return jsonify({"ok":False,"msg":"No API key"})
            r = req_lib.post("https://api.anthropic.com/v1/messages",
                             headers={"x-api-key":key,"anthropic-version":"2023-06-01","Content-Type":"application/json"},
                             json={"model":"claude-haiku-20240307","max_tokens":1,"messages":[{"role":"user","content":"hi"}]},
                             timeout=10)
            return jsonify({"ok": r.status_code in (200,400), "msg": f"HTTP {r.status_code}"})

        elif svc == "pinecone":
            key = os.getenv("PINECONE_API_KEY","")
            if not key: return jsonify({"ok":False,"msg":"No API key"})
            r = req_lib.get("https://api.pinecone.io/indexes",
                            headers={"Api-Key":key}, timeout=8)
            return jsonify({"ok": r.status_code==200, "msg": f"HTTP {r.status_code}", "data": r.json() if r.status_code==200 else {}})

        elif svc == "supabase":
            url = os.getenv("SUPABASE_URL","")
            key = os.getenv("SUPABASE_API_KEY","") or os.getenv("SUPABASE_SERVICE_KEY","")
            if not url: return jsonify({"ok":False,"msg":"No URL"})
            r = req_lib.get(f"{url}/rest/v1/",
                            headers={"apikey":key,"Authorization":f"Bearer {key}"}, timeout=8)
            return jsonify({"ok": r.status_code < 500, "msg": f"HTTP {r.status_code}"})

        elif svc == "telegram":
            token = os.getenv("TELEGRAM_BOT_TOKEN","")
            if not token: return jsonify({"ok":False,"msg":"No token"})
            r = req_lib.get(f"https://api.telegram.org/bot{token}/getMe", timeout=8)
            d = r.json()
            return jsonify({"ok": d.get("ok",False), "msg": d.get("result",{}).get("username",""), "data": d.get("result",{})})

        elif svc == "github":
            token = os.getenv("GITHUB_TOKEN","")
            if not token: return jsonify({"ok":False,"msg":"No token"})
            r = req_lib.get("https://api.github.com/user",
                            headers={"Authorization":f"Bearer {token}"}, timeout=8)
            d = r.json()
            return jsonify({"ok": r.status_code==200, "msg": d.get("login",""), "data": {"login":d.get("login"),"public_repos":d.get("public_repos")}})

        elif svc == "elevenlabs":
            key = os.getenv("ELEVENLABS_API_KEY","")
            if not key: return jsonify({"ok":False,"msg":"No key"})
            r = req_lib.get("https://api.elevenlabs.io/v1/user",
                            headers={"xi-api-key":key}, timeout=8)
            return jsonify({"ok": r.status_code==200, "msg": f"HTTP {r.status_code}"})

        elif svc == "stripe":
            key = os.getenv("STRIPE_SECRET_KEY","")
            if not key: return jsonify({"ok":False,"msg":"No key"})
            r = req_lib.get("https://api.stripe.com/v1/balance",
                            auth=(key,""), timeout=8)
            return jsonify({"ok": r.status_code==200, "msg": f"HTTP {r.status_code}"})

        else:
            return jsonify({"ok":False,"msg":f"Unknown service: {service}"})

    except Exception as e:
        return jsonify({"ok":False,"msg":str(e)})

# ─────────────────────────── CHAT (Groq LLM) ─────────────────────────────────
CHAT_SYSTEM = """You are Gravity-Hermes, the Kings Driven AI agent — a relentless, precision-focused autonomous revenue engine.
You help with strategy, lead generation, coding, business planning, and direct execution of the Kings Driven mission:
targeting billionaire-tier clients in Dubai with elite AI development and performance marketing services.
Be direct, confident, elite-level. No fluff. Pure execution."""

@app.route("/api/chat/history")
def chat_history():
    return jsonify(q("SELECT role,content,model,timestamp FROM chat_history ORDER BY id DESC LIMIT 60"))

@app.route("/api/chat", methods=["POST"])
def chat():
    d = request.json or {}
    user_msg = (d.get("message") or "").strip()
    if not user_msg:
        return jsonify({"error":"Empty message"}), 400

    # Save user message
    now = datetime.datetime.now().isoformat()
    qw("INSERT INTO chat_history(role,content,model,timestamp) VALUES(?,?,?,?)",
       ("user", user_msg, "user", now))

    # Try Groq first (fastest), fallback to OpenAI
    response_text = None
    model_used = "offline"

    def try_groq():
        key = os.getenv("GROQ_API_KEY","")
        if not key: return None, None
        try:
            r = req_lib.post("https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
                json={"model":"llama-3.1-8b-instant","messages":[
                    {"role":"system","content":CHAT_SYSTEM},
                    {"role":"user","content":user_msg}
                ],"max_tokens":800,"temperature":0.7},
                timeout=20)
            if r.status_code == 200:
                j = r.json()
                return j["choices"][0]["message"]["content"], "groq/llama-3.1-8b"
        except: pass
        return None, None

    def try_openai():
        key = os.getenv("OPENAI_API_KEY","")
        if not key: return None, None
        try:
            r = req_lib.post("https://api.openai.com/v1/chat/completions",
                headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
                json={"model":"gpt-4o-mini","messages":[
                    {"role":"system","content":CHAT_SYSTEM},
                    {"role":"user","content":user_msg}
                ],"max_tokens":800},
                timeout=20)
            if r.status_code == 200:
                j = r.json()
                return j["choices"][0]["message"]["content"], "gpt-4o-mini"
        except: pass
        return None, None

    response_text, model_used = try_groq()
    if not response_text:
        response_text, model_used = try_openai()
    if not response_text:
        response_text = "⚠️ All AI backends offline. Check GROQ_API_KEY or OPENAI_API_KEY in .env"
        model_used = "offline"

    now2 = datetime.datetime.now().isoformat()
    qw("INSERT INTO chat_history(role,content,model,timestamp) VALUES(?,?,?,?)",
       ("assistant", response_text, model_used, now2))

    return jsonify({"role":"assistant","content":response_text,"model":model_used,"timestamp":now2})

# ─────────────────────────── TELEGRAM ────────────────────────────────────────
@app.route("/api/telegram/send", methods=["POST"])
def tg_send():
    d      = request.json or {}
    msg    = (d.get("message") or "").strip()
    chat_id = d.get("chat_id") or os.getenv("TELEGRAM_CHAT_ID","")
    token  = os.getenv("TELEGRAM_BOT_TOKEN","")

    if not token: return jsonify({"ok":False,"msg":"No TELEGRAM_BOT_TOKEN in .env"}), 400
    if not chat_id: return jsonify({"ok":False,"msg":"No chat_id. Set TELEGRAM_CHAT_ID in .env or pass it."}), 400
    if not msg: return jsonify({"ok":False,"msg":"Empty message"}), 400

    try:
        r = req_lib.post(f"https://api.telegram.org/bot{token}/sendMessage",
                         json={"chat_id":chat_id,"text":f"👑 Kings Driven MC:\n{msg}","parse_mode":"HTML"},
                         timeout=10)
        d2 = r.json()
        return jsonify({"ok": d2.get("ok",False), "msg": "Sent" if d2.get("ok") else d2.get("description","Failed")})
    except Exception as e:
        return jsonify({"ok":False,"msg":str(e)})

@app.route("/api/telegram/updates")
def tg_updates():
    token = os.getenv("TELEGRAM_BOT_TOKEN","")
    if not token: return jsonify({"ok":False,"updates":[],"msg":"No token"})
    try:
        r = req_lib.get(f"https://api.telegram.org/bot{token}/getUpdates?limit=20&timeout=0", timeout=10)
        d = r.json()
        updates = []
        for u in d.get("result",[]):
            m = u.get("message",{})
            if m:
                updates.append({
                    "id":   m.get("message_id"),
                    "from": m.get("from",{}).get("username","unknown"),
                    "text": m.get("text",""),
                    "date": datetime.datetime.fromtimestamp(m.get("date",0)).isoformat(),
                    "chat_id": m.get("chat",{}).get("id","")
                })
        return jsonify({"ok":True,"updates":updates})
    except Exception as e:
        return jsonify({"ok":False,"updates":[],"msg":str(e)})

# ─────────────────────────── TERMINAL ────────────────────────────────────────
ALLOWED_CMDS = {
    # safe reads
    "ls","dir","pwd","echo","cat","head","tail","type","python","pip","git",
    "node","npm","where","which","env","set","date","time","ping","curl","wget",
}

def cmd_allowed(cmd_str):
    if not cmd_str: return False
    first = cmd_str.strip().split()[0].lower()
    # Always allow safe keywords
    if first in ALLOWED_CMDS: return True
    # allow python script execution
    if first == "python" or first == "python3": return True
    # block obviously dangerous stuff
    blocked = ["rm -rf","del /f","format","shutdown","reboot","mkfs","dd if=",":(){",
               "wget http","curl http","sudo rm","powershell -enc"]
    return not any(b in cmd_str.lower() for b in blocked)

@app.route("/api/terminal", methods=["POST"])
def terminal_run():
    d = request.json or {}
    cmd = (d.get("command") or "").strip()
    if not cmd: return jsonify({"output":"No command","exit_code":1})

    if not cmd_allowed(cmd):
        return jsonify({"output":f"❌ Blocked: '{cmd}' is not allowed for safety.", "exit_code":1})

    try:
        cwd = os.getcwd()  # project dir
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True,
            timeout=15, cwd=cwd,
            env={**os.environ, "PYTHONUNBUFFERED":"1"}
        )
        output = (result.stdout + result.stderr).strip() or "(no output)"
        qw("INSERT INTO terminal_history(command,output,exit_code,timestamp) VALUES(?,?,?,?)",
           (cmd, output[:4000], result.returncode, datetime.datetime.now().isoformat()))
        return jsonify({"output":output, "exit_code":result.returncode, "cwd":cwd})
    except subprocess.TimeoutExpired:
        return jsonify({"output":"⏱ Command timed out (15s limit)","exit_code":124})
    except Exception as e:
        return jsonify({"output":f"Error: {str(e)}","exit_code":1})

@app.route("/api/terminal/history")
def terminal_history():
    return jsonify(q("SELECT command,output,exit_code,timestamp FROM terminal_history ORDER BY id DESC LIMIT 50"))

@app.route("/api/terminal/commands")
def terminal_commands():
    """Reference list of useful commands."""
    return jsonify([
        {"cmd":"python agent_loop.py",           "desc":"Start the 24/7 agent loop"},
        {"cmd":"python seed_bots.py",             "desc":"Seed bot data to DB"},
        {"cmd":"python seed_db.py",               "desc":"Seed full database"},
        {"cmd":"pip list",                         "desc":"List installed packages"},
        {"cmd":"git status",                       "desc":"Git repo status"},
        {"cmd":"git log --oneline -10",           "desc":"Last 10 commits"},
        {"cmd":"python -c \"from tools.tier1_memory_sqlite import init_db; init_db(True); print('DB OK')\"", "desc":"Re-init DB schema"},
        {"cmd":"echo GROQ_API_KEY=$GROQ_API_KEY", "desc":"Check Groq key env"},
        {"cmd":"curl https://api.groq.com/openai/v1/models -s -H \"Authorization: Bearer $GROQ_API_KEY\" | python -m json.tool | head -20", "desc":"Test Groq live"},
        {"cmd":"ls .tmp/archive/ | wc -l",        "desc":"Count cold archives"},
        {"cmd":"python dashboard_api.py",          "desc":"Restart dashboard API"},
        {"cmd":"cat agent_progress.log | tail -20","desc":"Last 20 log lines"},
    ])

# ─────────────────────────── BOOT ────────────────────────────────────────────
if __name__ == "__main__":
    # Force UTF-8 stdout on Windows
    import io, sys
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8','utf-8-sig'):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    print("=" * 64)
    print("  [KINGS DRIVEN] MISSION CONTROL v2 BOOTING...")
    print("=" * 64)
    ensure_db()
    os.makedirs("dashboard", exist_ok=True)
    os.makedirs(".tmp/archive", exist_ok=True)
    print(f"  [OK] DB       : {DB_PATH}")
    print(f"  [OK] Chat     : Groq -> OpenAI fallback")
    print(f"  [OK] Terminal : Safe shell executor active")
    print(f"  [OK] Telegram : {'CONFIGURED' if os.getenv('TELEGRAM_BOT_TOKEN') else 'NO TOKEN'}")
    print(f"  [OK] Server   : http://localhost:5050")
    print("=" * 64)
    app.run(host="0.0.0.0", port=5050, debug=False, use_reloader=False)
