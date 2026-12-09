"""Public research preview API. No media uploads or model inference."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AERIS AI Research Preview", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://aeris-ai-hazel.vercel.app"],
    allow_methods=["GET"],
    allow_headers=["Accept"],
)

@app.get("/")
@app.get("/health")
def health():
    return {"status": "ok", "service": "AERIS AI Research Preview", "mode": "research_preview", "inference_available": False}

@app.get("/research")
def research():
    return {"title": "AERIS AI", "purpose": "Non-operational research portfolio preview", "media_uploads": False, "inference_available": False}
