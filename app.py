import json
import logging
import os
import sys

from flask import Flask, jsonify


class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "time": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
        })


handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
log = logging.getLogger("app")
log.addHandler(handler)
log.setLevel(logging.INFO)

app = Flask(__name__)
GREETING = os.getenv("GREETING", "Hello, DevOps!")


@app.route("/")
def index():
    log.info("GET / handled")
    return jsonify(message=GREETING)


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/error")
def error():
    log.error("Simulated error on /error")
    return jsonify(error="simulated"), 500