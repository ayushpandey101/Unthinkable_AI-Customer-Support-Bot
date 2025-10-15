import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional

class Database:
    def __init__(self, db_name='customer_support.db'):
        self.db_name = db_name
        self.init_db()
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'active',
                escalated INTEGER DEFAULT 0,
                user_info TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,
                content TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                metadata TEXT,
                FOREIGN KEY (session_id) REFERENCES sessions(session_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_session(self, session_id: str, user_info: Dict = None) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'INSERT INTO sessions (session_id, user_info) VALUES (?, ?)',
                (session_id, json.dumps(user_info) if user_info else None)
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    def add_message(self, session_id: str, role: str, content: str, metadata: Dict = None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'INSERT INTO messages (session_id, role, content, metadata) VALUES (?, ?, ?, ?)',
            (session_id, role, content, json.dumps(metadata) if metadata else None)
        )
        
        cursor.execute(
            'UPDATE sessions SET updated_at = CURRENT_TIMESTAMP WHERE session_id = ?',
            (session_id,)
        )
        
        conn.commit()
        conn.close()
    
    def get_conversation_history(self, session_id: str, limit: int = 10) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            '''SELECT role, content, timestamp, metadata 
               FROM messages 
               WHERE session_id = ? 
               ORDER BY timestamp DESC 
               LIMIT ?''',
            (session_id, limit)
        )
        
        messages = []
        for row in cursor.fetchall():
            messages.append({
                'role': row['role'],
                'content': row['content'],
                'timestamp': row['timestamp'],
                'metadata': json.loads(row['metadata']) if row['metadata'] else None
            })
        
        conn.close()
        return list(reversed(messages))
    
    def escalate_session(self, session_id: str, reason: str):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'UPDATE sessions SET escalated = 1, status = ? WHERE session_id = ?',
            ('escalated', session_id)
        )
        
        conn.commit()
        conn.close()
    
    def get_session_status(self, session_id: str) -> Optional[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT * FROM sessions WHERE session_id = ?',
            (session_id,)
        )
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'session_id': row['session_id'],
                'created_at': row['created_at'],
                'updated_at': row['updated_at'],
                'status': row['status'],
                'escalated': bool(row['escalated']),
                'user_info': json.loads(row['user_info']) if row['user_info'] else None
            }
        return None