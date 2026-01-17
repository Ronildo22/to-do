FROM python:3.13.10-slim

WORKDIR /app

EXPOSE 5000

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "src/app/main.py"]