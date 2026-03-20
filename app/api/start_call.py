from fastapi import APIRouter
from app.services.conversation_manager import start_new_call
from app.models.response_models import VoiceResponse

router = APIRouter()

@router.post("/start-call", response_model=VoiceResponse)
async def start_call():
    """
    Starts a new AI sales call.
    Agent speaks first.
    """
    response = await start_new_call()

    return VoiceResponse(
        message=response["text"],
        audio_url=response["audio"]
    )