import uuid
import os
import edge_tts

RECORDINGS_DIR = "recordings"


async def text_to_speech(text: str, lang="en"):

    if not os.path.exists(RECORDINGS_DIR):
        os.makedirs(RECORDINGS_DIR)

    filename = f"{uuid.uuid4()}.mp3"
    filepath = os.path.join(RECORDINGS_DIR, filename)

    # 🎤 Voice selection
    if lang == "hi":
        voice = "hi-IN-SwaraNeural"
    else:
        voice = "en-US-AriaNeural"

    communicate = edge_tts.Communicate(text, voice)

    await communicate.save(filepath)

    print("Audio saved:", filepath)

    return filename