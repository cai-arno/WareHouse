FROM python:3.11-slim
WORKDIR /app

# Copy pre-downloaded wheels
COPY wheels/ /wheels/
COPY requirements.txt .

# Install from local wheels first, fallback to pip install
RUN pip install --no-cache-dir --no-index --find-links=/wheels/ -r requirements.txt || \
    pip install --no-cache-dir -r requirements.txt

COPY ./app ./app
EXPOSE 8888
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8888"]