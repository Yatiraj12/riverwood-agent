# app/utils/audio_utils.py

import os
import uuid

UPLOAD_FOLDER = "recordings"


async def save_audio_file(file):
    """
    Save uploaded audio file to recordings folder
    """

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_extension = file.filename.split(".")[-1]

    filename = f"{uuid.uuid4()}.{file_extension}"

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    return file_path