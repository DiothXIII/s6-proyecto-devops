# Imagen base de Python
FROM python:3.12-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias
COPY api/requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código fuente y las pruebas
COPY api/src/ ./src/
COPY api/tests/ ./tests/

# Puerto interno de la API
EXPOSE 5000

# Ejecutar la aplicación
CMD ["python", "src/app.py"]