# app/models/call_models.py

from pydantic import BaseModel


class StartCallRequest(BaseModel):
    """
    Request model for starting a call
    """
    user_id: str | None = None


class UserMessageRequest(BaseModel):
    """
    Request model for user text message
    """
    message: str