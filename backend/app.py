from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from chatbot import get_chatbot_response
from image_analyzer import analyze_image

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(payload: dict):
    user_input = payload.get("message", "")
    reply = get_chatbot_response(user_input)
    return {"reply": reply}

@app.post("/analyze-image")
async def analyze(file: UploadFile = File(...)):
    prediction = analyze_image(await file.read())
    return {"prediction": prediction}
