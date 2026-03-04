FROM python:3.12-slim

WORKDIR /app

RUN pip install fastapi==0.115.5 uvicorn[standard]==0.32.0 kafka-python==2.0.2

COPY event-driven /app

EXPOSE 5002

CMD ["uvicorn", "services.orders.app:app", "--host", "0.0.0.0", "--port", "5002"]

