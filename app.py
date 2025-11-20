import os
from flask import Flask, jsonify, request

def create_app():
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "service": "Task API Service",
            "description": "A cloud-hosted Flask API running on Render.",
            "available_endpoints": {
                "/": "API metadata",
                "/hello": "Basic greeting endpoint",
                "/health": "Service health check",
                "/info": "Service information"
            },
            "status": "running",
            "version": "1.0.0"
        })

    @app.route("/hello", methods=["GET"])
    def hello():
        user = request.args.get("user", "cloud user")
        return jsonify({
            "message": f"Hello, {user}! Welcome to the Task API.",
            "status": "ok"
        })

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({
            "health": "healthy",
            "status": "running",
            "uptime": "stable"
        })

    @app.route("/info", methods=["GET"])
    def info():
        return jsonify({
            "service_name": "Task API",
            "technology": "Python + Flask",
            "deployment": "Render Cloud Platform",
            "author": "Your Name",
            "version": "1.0.0"
        })

    return app

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
