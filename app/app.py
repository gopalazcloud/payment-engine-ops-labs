
from flask import Flask, jsonify, request
import os
import time

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "service": "payment-engine",
        "status": "ok",
        "message": "Payment Engine is running 🚀",
        "timestamp": int(time.time())
    })

@app.route('/health')
def health():
    return "OK", 200

@app.route('/pay', methods=['POST'])
def pay():
    data = request.get_json(force=True, silent=True) or {}
    amount = data.get("amount", 0)
    currency = data.get("currency", "USD")
    # Simulate processing
    time.sleep(0.2)
    return jsonify({
        "status": "AUTHORIZED",
        "amount": amount,
        "currency": currency,
        "txn_id": f"txn_{int(time.time())}"
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
