from datetime import datetime, timezone

from flask import Flask, jsonify, request, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

attempts = Counter(
    "log_attempts",
    "Liczba prob sprawdzania hasel",
    ["found"]
)


@app.post("/log")
def log_attempt():
    data = request.get_json(silent=True) or {}

    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": bool(data.get("found")),
    }

    attempts.labels(found=str(entry["found"]).lower()).inc()

    print(f"log: {entry}", flush=True)
    return jsonify({"status": "logged"}), 201


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})