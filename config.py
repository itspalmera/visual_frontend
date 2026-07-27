import os

# Si estás probando en local usa http://127.0.0.1:8000
# En producción puedes cambiarlo por la URL de Render
API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000/api/v1")