import json
import pickle


# Cargar modelo entrenado
with open("app/model.pkl", "rb") as file:
    modelo = pickle.load(file)


# Cargar respuestas predefinidas
with open("app/responses.json", "r", encoding="utf-8") as file:
    respuestas = json.load(file)


def detectar_por_reglas(texto: str) -> str | None:
    """
    Aplica reglas básicas para detectar incidencias claras
    antes de usar el modelo de aprendizaje automático.
    """

    texto = texto.lower()

    reglas = {
        "vpn": [
            "vpn", "acceso remoto", "red desde casa"
        ],
        "password": [
            "contraseña", "clave", "password", "usuario bloqueado",
            "cuenta bloqueada", "no puedo iniciar sesión", "login"
        ],
        "correo": [
            "correo", "email", "emails", "outlook", "buzón",
            "mensajes", "sincroniza"
        ],
        "internet": [
            "internet", "wifi", "red lenta", "navegar",
            "páginas web", "conexion lenta", "conexión lenta",
            "se corta internet"
        ],
        "impresora": [
            "impresora", "imprimir", "cola de impresión",
            "papel", "tinta"
        ],
        "rendimiento": [
            "ordenador lento", "equipo lento", "pc lento",
            "se congela", "bloqueado", "tarda mucho",
            "no responde"
        ],
        "software": [
            "programa", "aplicación", "software", "instalar",
            "actualizar"
        ]
    }

    for categoria, palabras_clave in reglas.items():
        for palabra in palabras_clave:
            if palabra in texto:
                return categoria

    return None


def responder_consulta(pregunta_usuario: str) -> dict:
    """
    Recibe una consulta del usuario, aplica reglas básicas,
    usa el modelo de IA si es necesario y devuelve una respuesta.
    """

    if not pregunta_usuario or pregunta_usuario.strip() == "":
        return {
            "categoria": "desconocido",
            "titulo": respuestas["desconocido"]["titulo"],
            "respuesta": "Debes escribir una consulta para que el asistente pueda ayudarte."
        }

    # 1. Intentar detectar primero mediante reglas
    categoria = detectar_por_reglas(pregunta_usuario)

    # 2. Si no hay regla clara, usar modelo IA
    if categoria is None:
        categoria = modelo.predict([pregunta_usuario])[0]

    # 3. Obtener respuesta asociada
    respuesta = respuestas.get(categoria, respuestas["desconocido"])

    return {
        "categoria": categoria,
        "titulo": respuesta["titulo"],
        "respuesta": respuesta["respuesta"]
    }