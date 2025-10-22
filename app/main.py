
from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, CollectorRegistry, CONTENT_TYPE_LATEST
from prometheus_client import multiprocess
import time
import datetime

app = Flask(__name__)

REQUEST_COUNT = Counter('taskproject_requests_total', 'Total HTTP requests')

@app.route('/')
def hello():
    REQUEST_COUNT.inc()
    return jsonify({
        "message": "Hello from Task-project DevOps Pipeline!",
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    })

@app.route('/metrics')
def metrics():
    # Use the default registry
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)

