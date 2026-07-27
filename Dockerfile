# Usamos una imagen oficial de Python optimizada para desarrollo
# FROM mcr.microsoft.com/devcontainers/python:1-3.11-bullseye
FROM python:3.14.6
WORKDIR /app

# Copiamos el archiovo de librerias al contenedor
COPY requirements.txt .

# Instalamos las librerias necesarias
RUN pip3 install --no-cache-dir  -r requirements.txt

COPY . .
CMD [ "bash" ]