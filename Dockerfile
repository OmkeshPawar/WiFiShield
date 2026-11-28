
FROM python:3.11-slim

WORKDIR /app

COPY . .

CMD ["python", "src/wifi_simulatory.py"]
