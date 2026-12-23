# syntax=docker/dockerfile:1
# Hardened Python runner. compose.yaml adds the rest of the sandbox: read-only
# root FS, tmpfs /tmp, no capabilities, no-new-privileges, an internal-only
# network, and memory/CPU/PID caps.
ARG PYTHON_VERSION=3.13
FROM docker.io/library/python:${PYTHON_VERSION}-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY . /app
RUN useradd --system --uid 10002 --no-create-home --shell /usr/sbin/nologin runner && \
    chmod -R a-w /app
ENV DOJO_SANDBOXED=1
USER 10002:10002
EXPOSE 9292
CMD ["python", "server.py", "--host", "0.0.0.0", "--port", "9292"]
