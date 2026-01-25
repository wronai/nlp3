# Data API Tester - Multi-source validation framework
FROM python:3.11-slim

LABEL maintainer="WronAI <contact@wronai.com>"
LABEL description="Universal Data API Testing & Validation Framework"
LABEL version="1.0.0"

# System dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    jq \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create app user
RUN useradd -m -s /bin/bash tester
WORKDIR /app

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/
COPY tests/ ./tests/
COPY schemas/ ./schemas/
COPY config/ ./config/
COPY examples/ ./examples/
COPY entrypoint.sh .

RUN chmod +x entrypoint.sh && chown -R tester:tester /app

USER tester

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "from src.api_tester import APITester; print('OK')" || exit 1

ENTRYPOINT ["./entrypoint.sh"]
CMD ["--help"]
