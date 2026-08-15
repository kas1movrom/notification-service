FROM python:3.11-slim

WORKDIR /app

RUN pip install "fastapi>=0.121.3,<0.122.0" "uvicorn>=0.38.0,<0.39.0" "ruff>=0.14.5,<0.15.0" "pydantic-settings>=2.12.0,<3.0.0" "pydantic[email]>=2.12.4,<3.0.0" "redis>=7.1.0,<8.0.0" "python-json-logger>=4.0.0,<5.0.0" "pytest>=9.0.2,<10.0.0" "httpx>=0.28.1,<0.29.0" "pytest-asyncio>=1.3.0,<2.0.0" "pytest-mock>=3.15.1,<4.0.0"

COPY . .

CMD ["sh", "-c", "uvicorn --host 0.0.0.0 main:app --port 8080"]