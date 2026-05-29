from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

app = FastAPI()

class ChatRequest(BaseModel):
    role: str
    message: str

def build_prompt(role, user_message):
    prompts = {
        "profesor": f"""
Eres un profesor experto.

Responde de forma educativa, clara y detallada.
Utiliza ejemplos simples.
Ayuda al estudiante a comprender el tema.

Pregunta:
{user_message}
""",
        "programador": f"""
Eres un programador senior.

Responde de forma técnica.
Incluye ejemplos de código cuando sea necesario.
Explica buenas prácticas.

Pregunta:
{user_message}
""",
        "psicologo": f"""
Eres un psicólogo empático.

Responde con empatía y comprensión.
Ayuda emocionalmente al usuario.
Mantén un tono amable.

Pregunta:
{user_message}
""",
        "negocios": f"""
Eres un experto en negocios.

Responde con enfoque empresarial.
Da recomendaciones estratégicas.
Analiza oportunidades y riesgos.

Pregunta:
{user_message}
"""
    }
    return prompts.get(role.lower(), user_message)

def ask_gemini(prompt):
    headers = {
        "Content-Type": "application/json"
    }
    body = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }
    response = requests.post(
        GEMINI_URL,
        headers=headers,
        json=body
    )
    data = response.json()
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "Error al generar respuesta"

@app.post("/chat")
def chat(req: ChatRequest):
    prompt = build_prompt(req.role, req.message)
    ai_response = ask_gemini(prompt)
    return {
        "role": req.role,
        "question": req.message,
        "response": ai_response
    }

@app.get("/")
def home():
    return {
        "message": "API Chat Inteligente funcionando"
    }
