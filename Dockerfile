FROM python:3.12-slim
WORKDIR /app
COPY backend/constraints.txt constraints.txt
COPY ai ai
COPY backend backend
RUN pip install --no-cache-dir -c constraints.txt ./ai ./backend
ENV PORT=8000 PYTHONUNBUFFERED=1 AGENTHIRE_FRONTEND_URL=http://localhost:3000
CMD ["python", "-m", "server.run_container"]
