#!/usr/bin/env python3
"""
Basic Flask web application for Docker containerization example.
"""

from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return jsonify({
        "message": "Hello from Docker!",
        "status": "success"
    })

@app.route('/info')
def info():
    return jsonify({
        "title": "Docker Basic App",
        "description": "A simple containerized Flask application",
        "version": "1.0.0"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
