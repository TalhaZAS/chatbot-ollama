from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from inference import translate_text
import uvicorn
import os

app = FastAPI(title="Translation API")

# Serve frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def index():
    return FileResponse(os.path.join("static", "chatbot.html"))

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()

    text = data.get("text", "")
    from_lang = data.get("from_lang", "en")
    to_lang = data.get("to_lang", "zh")

    direction = f"{from_lang}-to-{to_lang}"
    translated = translate_text(text, direction)

    return {"translated_text": translated}


if __name__ == "__main__":
    uvicorn.run("server:app", host="127.0.0.1", port=9000, reload=True)
