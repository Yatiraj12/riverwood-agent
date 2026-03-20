import uuid
import re

from app.memory.memory_manager import (
    start_conversation,
    save_user_message,
    save_agent_message,
    get_conversation_history
)

from app.services.llm_service import generate_llm_response
from app.services.tts_service import text_to_speech
from app.rag.retriever import retrieve_context


current_session = None
current_language = "en"


# 🎤 Human fallback
FALLBACK_RESPONSES = {
    "en": "Sorry, I didn’t catch that clearly. Could you please repeat or speak a bit louder?",
    "hi": "माफ़ कीजिए, मैं आपकी बात ठीक से समझ नहीं पाया। क्या आप दोबारा या थोड़ा ज़ोर से बोल सकते हैं?"
}

# 👋 Ending messages
ENDING_RESPONSES = {
    "en": "Thank you for your time. Have a great day!",
    "hi": "धन्यवाद! आपका दिन शुभ हो!"
}


# 🔥 FINAL NORMALIZATION (FIXES YOUR BUG)
def normalize_input(text: str) -> str:
    if not text:
        return ""

    text = text.lower().strip()

    # ✅ REMOVE punctuation (CRITICAL FIX)
    text = re.sub(r"[^\w\s]", "", text)

    corrections = {
        "riva": "riverwood",
        "riva rude": "riverwood",
        "river rude": "riverwood",
        "riva wood": "riverwood",
        "riverwood estate": "riverwood estates",

        "englich": "english",
        "инглич": "english",
        "inglish": "english",
        "ingiliz": "english",  # 🔥 your case fixed

        "hind": "hindi",
        "hindi language": "hindi"
    }

    for wrong, correct in corrections.items():
        if wrong in text:
            text = text.replace(wrong, correct)

    return text.strip()


async def start_new_call():

    global current_session, current_language

    current_session = str(uuid.uuid4())
    current_language = "en"

    start_conversation(current_session)

    en_text = """
Hello, this is Riverwood Estates calling.

For English, please say English.
"""

    hi_text = "हिंदी में बात करने के लिए कृपया हिंदी बोलें।"

    en_audio = await text_to_speech(en_text, lang="en")
    hi_audio = await text_to_speech(hi_text, lang="hi")

    return {
        "text": en_text + "\n" + hi_text,
        "audio_sequence": [en_audio, hi_audio]
    }


async def process_user_message(user_message: str):

    global current_session, current_language

    print("User said:", user_message)

    # 🔹 Normalize input
    user_lower = normalize_input(user_message)

    # 🔹 Empty check
    if not user_lower:
        fallback = FALLBACK_RESPONSES[current_language]
        audio = await text_to_speech(fallback, lang=current_language)
        return {"text": fallback, "audio": audio, "end_call": False}

    # 🌐 LANGUAGE SWITCH (🔥 FIXED ORDER)
    if "english" in user_lower:
        current_language = "en"

        response = "Sure, I will continue in English. What would you like to know?"
        audio = await text_to_speech(response, lang="en")

        return {"text": response, "audio": audio, "end_call": False}

    if any(word in user_lower for word in ["hindi", "हिंदी"]):
        current_language = "hi"

        response = "ठीक है, अब मैं हिंदी में बात करूंगा। आप क्या जानना चाहते हैं?"
        audio = await text_to_speech(response, lang="hi")

        return {"text": response, "audio": audio, "end_call": False}

    # 🚫 Noise detection (AFTER language detection)
    if len(user_lower.split()) <= 1:
        fallback = FALLBACK_RESPONSES[current_language]
        audio = await text_to_speech(fallback, lang=current_language)
        return {"text": fallback, "audio": audio, "end_call": False}

    # 🛑 CALL END
    if user_lower in ["thank you", "thanks", "bye", "goodbye"]:
        end_msg = ENDING_RESPONSES[current_language]
        audio = await text_to_speech(end_msg, lang=current_language)

        return {
            "text": end_msg,
            "audio": audio,
            "end_call": True
        }

    # 🔹 Ignore fillers
    if user_lower in ["ok", "okay", "hmm", "hmmm"]:
        return {"text": "", "audio": "", "end_call": False}

    # 🔥 Handle continuation
    if user_lower in ["tell more", "more", "continue", "and"]:
        user_message = "Explain more details about Riverwood Estates"

    # ---------- SAVE ----------
    save_user_message(current_session, user_message)

    history = get_conversation_history(current_session)

    # ---------- RAG ----------
    context = retrieve_context(user_message)

    # ---------- PROMPT ----------
    if current_language == "hi":
        system_prompt = """
आप Riverwood Estates के एक पेशेवर कॉल एजेंट हैं।
दिए गए ज्ञान के आधार पर उत्तर दें।
उत्तर 2-4 वाक्यों में दें।
प्राकृतिक और आकर्षक तरीके से जवाब दें।
"""
    else:
        system_prompt = """
You are a professional sales call agent from Riverwood Estates.
Answer only using the knowledge base.
Give responses in 2–4 sentences.
Sound natural and conversational.
"""

    prompt = f"""
{system_prompt}

Knowledge Base:
{context}

Conversation History:
{history}

User: {user_message}

Assistant:
"""

    # ---------- LLM ----------
    response = await generate_llm_response(prompt)

    if not response or len(response.strip()) < 3:
        fallback = FALLBACK_RESPONSES[current_language]
        audio = await text_to_speech(fallback, lang=current_language)
        return {"text": fallback, "audio": audio, "end_call": False}

    save_agent_message(current_session, response)

    # ---------- TTS ----------
    audio = await text_to_speech(response, lang=current_language)

    return {
        "text": response,
        "audio": audio,
        "end_call": False
    }