
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Download model at build time
RUN python -c "from transformers import pipeline; pipeline('text-generation', model='distilgpt2')"

EXPOSE 5000

CMD ["python", "app.py"]

