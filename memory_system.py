import sqlite3
import json
import os
from datetime import datetime

class MemorySystem:
    def __init__(self, db_path='memory.db'):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS facts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                key TEXT NOT NULL,
                value TEXT NOT NULL,
                importance INTEGER DEFAULT 1,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_conversations_session 
            ON conversations(session_id)
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_facts_session 
            ON facts(session_id)
        ''')
        
        conn.commit()
        conn.close()

    def add_message(self, session_id, role, content):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO conversations (session_id, role, content) VALUES (?, ?, ?)',
            (session_id, role, content)
        )
        conn.commit()
        conn.close()

    def get_conversation_history(self, session_id, limit=20):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT role, content FROM conversations 
               WHERE session_id = ? 
               ORDER BY timestamp DESC LIMIT ?''',
            (session_id, limit)
        )
        results = cursor.fetchall()
        conn.close()
        return list(reversed(results))

    def store_fact(self, session_id, key, value, importance=1):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            '''INSERT OR REPLACE INTO facts 
               (session_id, key, value, importance, timestamp) 
               VALUES (?, ?, ?, ?, ?)''',
            (session_id, key, value, importance, datetime.now())
        )
        conn.commit()
        conn.close()

    def get_facts(self, session_id, limit=50):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT key, value, importance FROM facts 
               WHERE session_id = ? 
               ORDER BY importance DESC, timestamp DESC LIMIT ?''',
            (session_id, limit)
        )
        results = cursor.fetchall()
        conn.close()
        return [{'key': r[0], 'value': r[1], 'importance': r[2]} for r in results]

    def build_context_prompt(self, session_id):
        history = self.get_conversation_history(session_id)
        facts = self.get_facts(session_id)
        
        context_parts = []
        
        if facts:
            facts_text = "\n".join([f"[记忆] {f['key']}: {f['value']}" 
                                    for f in facts[:10]])
            context_parts.append(f"已了解的信息:\n{facts_text}")
        
        return context_parts

    def clear_session(self, session_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM conversations WHERE session_id = ?', (session_id,))
        cursor.execute('DELETE FROM facts WHERE session_id = ?', (session_id,))
        conn.commit()
        conn.close()

    def get_all_sessions(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            'SELECT DISTINCT session_id, MAX(timestamp) as last_active FROM conversations GROUP BY session_id'
        )
        results = cursor.fetchall()
        conn.close()
        return [{'session_id': r[0], 'last_active': r[1]} for r in results]
