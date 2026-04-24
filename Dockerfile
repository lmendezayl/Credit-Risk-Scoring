FROM python:3.13-slim
WORKDIR /app
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin
COPY requirements.txt . 
RUN uv pip install --no-cache-dir -r requirements.txt
COPY api/ ./api/ 
COPY mlflow.db . 
COPY mlruns/ ./mlruns/
EXPOSE 8000
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
