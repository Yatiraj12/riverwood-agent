from app.services.llm_service import generate_llm_response
from app.memory.memory_manager import get_conversation_history
from app.agents.prompts import SYSTEM_PROMPT


async def riverwood_call_agent(user_message: str):
    """
    Main AI agent that processes user input and generates response
    """

    history = get_conversation_history()

    prompt = f"""
{SYSTEM_PROMPT}

Conversation History:
{history}

User: {user_message}

Assistant:
"""

    response = await generate_llm_response(prompt)

    return response