from app.chatbot import responder_consulta


consultas = [
    "No puedo conectarme a la VPN",
    "He olvidado mi contraseña",
    "La impresora no imprime",
    "Internet va muy lento",
    "Outlook no abre",
    "El ordenador va muy lento",
    "No puedo instalar un programa"
]

for consulta in consultas:
    resultado = responder_consulta(consulta)

    print("Consulta:", consulta)
    print("Categoría:", resultado["categoria"])
    print("Título:", resultado["titulo"])
    print("Respuesta:", resultado["respuesta"])
    print("-" * 80)