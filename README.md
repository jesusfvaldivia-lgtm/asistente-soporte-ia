# Asistente Virtual de Soporte Técnico con IA

## Descripción

Este proyecto consiste en el desarrollo de un asistente virtual basado en Inteligencia Artificial y Procesamiento de Lenguaje Natural para resolver consultas frecuentes de soporte técnico.

El sistema permite al usuario introducir una consulta en lenguaje natural y devuelve una respuesta automática con recomendaciones básicas para resolver la incidencia.

## Objetivo

El objetivo principal es implementar un chatbot capaz de clasificar preguntas frecuentes de soporte técnico y ofrecer respuestas automatizadas en tiempo real.

## Tecnologías utilizadas

- Python
- FastAPI
- Scikit-Learn
- Pandas
- Jinja2
- HTML
- CSS

## Modelo de Inteligencia Artificial

El sistema utiliza un enfoque híbrido:

1. Reglas basadas en palabras clave.
2. Modelo de aprendizaje automático supervisado.

El modelo se ha desarrollado mediante:

- TF-IDF para convertir el texto en vectores numéricos.
- Logistic Regression para clasificar la intención de la consulta.

## Categorías detectadas

El asistente puede clasificar consultas relacionadas con:

- VPN
- Contraseñas
- Correo electrónico
- Internet
- Impresoras
- Rendimiento del equipo
- Software

## Estructura del proyecto

```text
asistente_soporte_ia/
│
├── app/
│   ├── main.py
│   ├── chatbot.py
│   ├── model.pkl
│   └── responses.json
│
├── data/
│   └── soporte_tecnico.csv
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── train_model.py
├── test_chatbot.py
├── evaluar_chatbot.py
├── requirements.txt
└── README.md