FROM python:3.11-slim

WORKDIR /app

COPY generate_logs.py .

RUN mkdir /logs

CMD ["python", "generate_logs.py"]
