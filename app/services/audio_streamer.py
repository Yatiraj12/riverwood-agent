import os
from fastapi.responses import FileResponse

AUDIO_FOLDER = "recordings"

def stream_audio(filename: str):

    filepath = os.path.join(AUDIO_FOLDER, filename)

    if not os.path.exists(filepath):
        return {"error": "Audio file not found"}

    return FileResponse(
        path=filepath,
        media_type="audio/mpeg",
        filename=filename
    )