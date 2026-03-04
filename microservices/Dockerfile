FROM python:3.12-slim

WORKDIR /app

RUN pip install fastapi==0.115.5 uvicorn[standard]==0.32.0

COPY microservices /app

EXPOSE 5000

CMD ["uvicorn", "services.catalog.main:app", "--host", "0.0.0.0", "--port", "5000"]

