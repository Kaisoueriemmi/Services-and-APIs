FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY part2_soap/soap_service.py .

CMD ["python", "soap_service.py"]
