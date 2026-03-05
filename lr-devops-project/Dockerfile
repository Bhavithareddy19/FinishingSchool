FROM python3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-chace-dir -r requirements.txt

COPY app.py .
CMD ["python", "app.py"]
