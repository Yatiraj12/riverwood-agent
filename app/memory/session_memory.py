# app/memory/session_memory.py

from typing import Dict, List

# In-memory storage for all call sessions
SESSION_STORE: Dict[str, List[dict]] = {}


def create_session(session_id: str):
    """
    Create a new conversation session.
    """
    SESSION_STORE[session_id] = []


def add_message(session_id: str, role: str, message: str):
    """
    Add message to session history.
    role = "user" or "assistant"
    """
    if session_id not in SESSION_STORE:
        SESSION_STORE[session_id] = []

    SESSION_STORE[session_id].append({
        "role": role,
        "content": message
    })


def get_session_history(session_id: str):
    """
    Get full conversation history.
    """
    return SESSION_STORE.get(session_id, [])


def clear_session(session_id: str):
    """
    Delete session memory.
    """
    if session_id in SESSION_STORE:
        del SESSION_STORE[session_id]