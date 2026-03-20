# app/memory/memory_manager.py

from app.memory.session_memory import (
    create_session,
    add_message,
    get_session_history
)


def start_conversation(session_id: str):
    """
    Start a new conversation session
    """
    create_session(session_id)


def save_user_message(session_id: str, message: str):
    """
    Save user message
    """
    add_message(session_id, "user", message)


def save_agent_message(session_id: str, message: str):
    """
    Save AI agent response
    """
    add_message(session_id, "assistant", message)


def get_conversation_history(session_id: str):
    """
    Convert memory into formatted text for LLM
    """

    history = get_session_history(session_id)

    formatted_history = ""

    for msg in history:
        role = msg["role"]
        content = msg["content"]

        if role == "user":
            formatted_history += f"User: {content}\n"
        else:
            formatted_history += f"Assistant: {content}\n"

    return formatted_history