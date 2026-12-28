# TestPilot sandbox: runs LLM-generated tests in isolation.
# Network is disabled and CPU/memory are limited at `docker run` time.
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN pip install \
    "pytest==8.3.*" \
    "pytest-timeout==2.3.*" \
    "coverage==7.6.*" \
    "mutmut<3"

# Run as an unprivileged user
RUN useradd -m runner
USER runner
WORKDIR /work

CMD ["python", "-m", "pytest", "-q"]
