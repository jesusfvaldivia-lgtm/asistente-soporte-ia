import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


# 1. Cargar dataset
data = pd.read_csv("data/soporte_tecnico.csv")

X = data["pregunta"]
y = data["categoria"]

# 2. Separar datos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# 3. Crear pipeline PLN + modelo IA
modelo = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clasificador", LogisticRegression(max_iter=1000))
])

# 4. Entrenar modelo
modelo.fit(X_train, y_train)

# 5. Evaluar modelo
y_pred = modelo.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Precisión del modelo:", round(accuracy * 100, 2), "%")
print()
print("Informe de clasificación:")
print(classification_report(y_test, y_pred))

# 6. Guardar modelo entrenado
with open("app/model.pkl", "wb") as file:
    pickle.dump(modelo, file)

print()
print("Modelo guardado correctamente en app/model.pkl")

