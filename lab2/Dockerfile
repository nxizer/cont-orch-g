FROM python:3.12.16-slim-bookworm

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py ./
COPY templates/ ./templates/

USER 10001:10001
EXPOSE 5000
CMD ["gunicorn", "--no-control-socket", "--bind", "0.0.0.0:5000", "app:app"]
