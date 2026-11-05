FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    WIKI_DIR=/wiki \
    RAW_SOURCES_DIR=/sources \
    DOCS_DIR=/docs \
    METAMODEL_DIR=/metamodel \
    NOTATIONS_DIR=/notations

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY catalog.py .
COPY metamodel.py .
COPY help.md .
COPY templates ./templates
COPY static ./static

EXPOSE 8000

# One worker keeps the lifecycle state (last-seen timestamp, watchdog) coherent
# in a single process. A few threads handle a page render and the occasional
# lightweight /ping heartbeat concurrently. No request is held open anymore
# (the heartbeat replaced the SSE /events stream), so a small pool suffices and
# can never be starved — /stop is always serviceable. See DR-022.
# --no-control-socket: newer gunicorn (26 here) opens a Unix control socket by default;
# nothing here uses it, so it stays off, as it was under gunicorn 23.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", \
     "--worker-class", "gthread", "--workers", "1", "--threads", "4", \
     "--no-control-socket", \
     "app:app"]
