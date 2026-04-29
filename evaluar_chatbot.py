from app.chatbot import responder_consulta


pruebas = [
    {
        "pregunta": "No puedo conectarme a la VPN",
        "esperado": "vpn"
    },
    {
        "pregunta": "La VPN se corta continuamente",
        "esperado": "vpn"
    },
    {
        "pregunta": "He olvidado mi contraseña",
        "esperado": "password"
    },
    {
        "pregunta": "Mi cuenta está bloqueada",
        "esperado": "password"
    },
    {
        "pregunta": "Outlook no abre",
        "esperado": "correo"
    },
    {
        "pregunta": "No recibo correos",
        "esperado": "correo"
    },
    {
        "pregunta": "Internet va muy lento",
        "esperado": "internet"
    },
    {
        "pregunta": "No tengo conexión wifi",
        "esperado": "internet"
    },
    {
        "pregunta": "La impresora no imprime",
        "esperado": "impresora"
    },
    {
        "pregunta": "Los documentos se quedan en cola de impresión",
        "esperado": "impresora"
    },
    {
        "pregunta": "El ordenador va muy lento",
        "esperado": "rendimiento"
    },
    {
        "pregunta": "El equipo se queda bloqueado",
        "esperado": "rendimiento"
    },
    {
        "pregunta": "No puedo instalar un programa",
        "esperado": "software"
    },
    {
        "pregunta": "La aplicación se cierra sola",
        "esperado": "software"
    }
]


aciertos = 0

print("Evaluación del asistente virtual")
print("=" * 80)

for prueba in pruebas:
    resultado = responder_consulta(prueba["pregunta"])
    categoria_detectada = resultado["categoria"]

    correcto = categoria_detectada == prueba["esperado"]

    if correcto:
        aciertos += 1

    print("Pregunta:", prueba["pregunta"])
    print("Esperado:", prueba["esperado"])
    print("Detectado:", categoria_detectada)
    print("Resultado:", "CORRECTO" if correcto else "INCORRECTO")
    print("-" * 80)


total = len(pruebas)
precision = (aciertos / total) * 100

print("Resumen de evaluación")
print("=" * 80)
print("Total de pruebas:", total)
print("Aciertos:", aciertos)
print("Errores:", total - aciertos)
print("Precisión final:", round(precision, 2), "%")