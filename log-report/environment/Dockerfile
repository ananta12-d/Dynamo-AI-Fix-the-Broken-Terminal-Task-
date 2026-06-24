FROM python:3.11-slim@sha256:b1d9bf52f01f13b63ee26d528b9fb6f8bfccaf156bdadbf2d812bd2ba4ab57de

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log