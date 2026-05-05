FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY zenith_harrai_bot.py .

CMD ["python", "zenith_harrai_bot.py"]
