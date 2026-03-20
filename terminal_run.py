import asyncio
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os
from playsound import playsound

from app.services.conversation_manager import start_new_call, process_user_message
from app.services.stt_service import speech_to_text


print("🚀 Script started")


SAMPLE_RATE = 16000
DURATION = 4  # seconds


# 🎤 RECORD AUDIO
def record_audio():
    print("\n🎤 Speak now...")

    try:
        recording = sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        write(temp_file.name, SAMPLE_RATE, recording)

        return temp_file.name

    except Exception as e:
        print("❌ Recording error:", e)
        return None


# 🔊 PLAY AUDIO
def play_audio(filename):

    if not filename:
        print("⚠️ No audio file to play")
        return

    path = os.path.join("recordings", filename)

    if not os.path.exists(path):
        print("❌ Audio not found:", path)
        return

    try:
        print("🔊 Playing:", filename)
        playsound(path)
    except Exception as e:
        print("❌ Audio play error:", e)


# 🚀 MAIN LOOP
async def run_call():

    print("✅ Entered run_call")
    print("\n📞 Riverwood Voice Agent (Human-like Mode)\n")

    try:
        # Start call
        start = await start_new_call()

        print("🤖:", start["text"])

        # 🔥 Handle EN + HI audio sequence
        if "audio_sequence" in start:
            for audio in start["audio_sequence"]:
                play_audio(audio)
        else:
            play_audio(start["audio"])

    except Exception as e:
        print("❌ Error during start call:", e)
        return

    while True:

        try:
            # 🎤 Step 1: Record voice
            audio_path = record_audio()

            if not audio_path:
                continue

            # 🧠 Step 2: Speech → Text
            transcript = speech_to_text(audio_path)

            print("🧑 You said:", transcript)

            # 🤖 Step 3: Process message
            if not transcript or len(transcript.strip()) < 2:
                response = await process_user_message("")
            else:
                response = await process_user_message(transcript)

            print("\n🤖:", response["text"])

            # 🔊 Step 4: Play response
            play_audio(response["audio"])

            # 🛑 Step 5: END CALL HANDLING (NEW)
            if response.get("end_call"):
                print("\n📞 Call ended. Thank you!\n")
                break

        except Exception as e:
            print("❌ Error in loop:", e)


# ▶️ RUN SAFELY
if __name__ == "__main__":
    try:
        asyncio.run(run_call())
    except Exception as e:
        print("❌ FATAL ERROR:", e)