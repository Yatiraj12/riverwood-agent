from fastapi import APIRouter, UploadFile, File
from app.services.stt_service import speech_to_text
from app.utils.audio_utils import save_audio_file

router = APIRouter()

@router.post("/voice-input")
async def receive_voice(file: UploadFile = File(...)):
    """
    Receives user voice input and converts it to text.
    """

    file_path = await save_audio_file(file)

    user_text = speech_to_text(file_path)

    return {
        "transcript": user_text
    }