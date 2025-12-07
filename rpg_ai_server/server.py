from fastapi import FastAPI
from pydantic import BaseModel
import openai
import os

# Clé OpenAI depuis variable d'environnement
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/ask")
async def ask_chatgpt(request: PromptRequest):
    response = openai.ChatCompletion.create(
        model="gpt-5-mini",
        messages=[{"role": "user", "content": request.prompt}],
        temperature=0.7
    )
    return {"response": response['choices'][0]['message']['content']}
