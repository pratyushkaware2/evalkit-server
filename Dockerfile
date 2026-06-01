FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim
WORKDIR /app
COPY . .
RUN uv sync
EXPOSE 8000
CMD ["uv", "run", "evalkit_server.app:app", "--host", "0.0.0.0"]