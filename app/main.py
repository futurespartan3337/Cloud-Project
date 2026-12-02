import os
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = os.getenv("APP_VERSION", "v1.0.0")


@app.route("/")
def index():
    return jsonify({
        "service": "flask-cicd-demo",
        "version": APP_VERSION,
        "status": "ok",
        "banner": "CSCI-4335-Live-Demo"
    }), 200


@app.route("/healthz")
def healthz():
    return jsonify({"status": "healthy", "version": APP_VERSION}), 200


@app.route("/info")
def info():
    return jsonify({
        "service": "flask-cicd-demo",
        "version": APP_VERSION,
        "runtime": "k3s-flask-gunicorn"
    }), 200


@app.route("/version")
def version():
    return jsonify({
        "service": "flask-cicd-demo",
        "app_version": APP_VERSION,
        "deployment_target": "k3s"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
