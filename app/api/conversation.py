from fastapi import APIRouter
from pydantic import BaseModel
from app.services.conversation_manager import process_user_message
from app.models.response_models import VoiceResponse

router = APIRouter()

class UserMessage(BaseModel):
    message: str


@router.post("/conversation", response_model=VoiceResponse)
async def conversation(data: UserMessage):
    """
    Processes user message and generates AI response.
    """

    result = await process_user_message(data.message)

    return VoiceResponse(
        message=result["text"],
        audio_url=result["audio"]
    )