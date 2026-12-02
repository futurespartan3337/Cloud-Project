import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = os.getenv("APP_VERSION", "v1.0.0")
DEPLOY_ENV = os.getenv("DEPLOY_ENV", "production")


@app.route("/")
def index():
    return jsonify({
        "service": "flask-cicd-demo",
        "version": APP_VERSION,
        "status": "ok",
        "pod": socket.gethostname()
    }), 200


@app.route("/healthz")
def healthz():
    return jsonify({"status": "healthy", "version": APP_VERSION}), 200


@app.route("/info")
def info():
    return jsonify({
        "service": "flask-cicd-demo",
        "version": APP_VERSION,
        "environment": DEPLOY_ENV,
        "pod": socket.gethostname(),
        "runtime": "k3s-flask-gunicorn"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
