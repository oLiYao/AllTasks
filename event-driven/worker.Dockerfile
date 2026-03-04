FROM python:3.12-slim

WORKDIR /app

RUN pip install kafka-python==2.0.2

COPY event-driven /app

CMD ["python", "-m", "services.billing.worker"]

