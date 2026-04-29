from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.chatbot import responder_consulta


app = FastAPI(
    title="Asistente Virtual de Soporte Técnico",
    description="Chatbot basado en PLN para resolver consultas frecuentes de soporte técnico",
    version="1.0"
)


app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "resultado": None,
            "pregunta": ""
        }
    )


@app.post("/consultar", response_class=HTMLResponse)
def consultar_web(request: Request, pregunta: str = Form(...)):
    resultado = responder_consulta(pregunta)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "pregunta": pregunta,
            "resultado": resultado
        }
    )


@app.post("/chat")
def consultar_api(datos: dict):
    pregunta = datos.get("pregunta", "")
    resultado = responder_consulta(pregunta)
    return resultado