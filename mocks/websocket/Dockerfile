FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir websockets

COPY server.py .

EXPOSE 8765

CMD ["python", "server.py"]
