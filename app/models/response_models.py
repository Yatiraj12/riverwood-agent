# app/models/response_models.py

from pydantic import BaseModel


class VoiceResponse(BaseModel):
    """
    Standard response returned by the API
    """

    message: str
    audio_url: str