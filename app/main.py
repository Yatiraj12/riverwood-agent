# app/main.py

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

import os

from app.api.start_call import router as start_call_router
from app.api.voice_input import router as voice_input_router
from app.api.conversation import router as conversation_router
from app.api.health import router as health_router

from app.services.audio_streamer import stream_audio

app = FastAPI(
    title="Riverwood Voice Agent",
    description="AI Voice Sales Assistant for Riverwood Estates",
    version="1.0.0"
)


# -----------------------------
# Register API Routes
# -----------------------------

app.include_router(start_call_router, prefix="/api")
app.include_router(voice_input_router, prefix="/api")
app.include_router(conversation_router, prefix="/api")
app.include_router(health_router)


# -----------------------------
# Serve Frontend
# -----------------------------

app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
async def root():
    return FileResponse("app/static/index.html")


# -----------------------------
# Serve Generated Audio
# -----------------------------

@app.get("/audio/{filename}")
async def get_audio(filename: str):
    return stream_audio(filename)


# -----------------------------
# Startup Event
# -----------------------------

@app.on_event("startup")
async def startup_event():
    os.makedirs("recordings", exist_ok=True)
    print("🚀 Riverwood Voice Agent started")# app/main.py

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

import os

from app.api.start_call import router as start_call_router
from app.api.voice_input import router as voice_input_router
from app.api.conversation import router as conversation_router
from app.api.health import router as health_router

from app.services.audio_streamer import stream_audio

app = FastAPI(
    title="Riverwood Voice Agent",
    description="AI Voice Sales Assistant for Riverwood Estates",
    version="1.0.0"
)


# -----------------------------
# Register API Routes
# -----------------------------

app.include_router(start_call_router, prefix="/api")
app.include_router(voice_input_router, prefix="/api")
app.include_router(conversation_router, prefix="/api")
app.include_router(health_router)


# -----------------------------
# Serve Frontend
# -----------------------------

app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
async def root():
    return FileResponse("app/static/index.html")


# -----------------------------
# Serve Generated Audio
# -----------------------------

@app.get("/audio/{filename}")
async def get_audio(filename: str):
    return stream_audio(filename)


# -----------------------------
# Startup Event
# -----------------------------

@app.on_event("startup")
async def startup_event():
    os.makedirs("recordings", exist_ok=True)
    print("🚀 Riverwood Voice Agent started")