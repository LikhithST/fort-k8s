import os
from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

# INSECURE: Reading password from simple ENV var
DB_HOST = os.getenv("DB_HOST", "bank-db")
DB_PASS = os.getenv("DB_PASSWORD", "password123") 

@app.route('/')
def home():
    return jsonify({"message": "Bank API is Online", "status": "Vulnerable"})

@app.route('/balance')
def balance():
    # Mocking a DB connection check
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database="postgres",
            user="postgres",
            password=DB_PASS
        )
        return jsonify({"user": "admin", "balance": "$1,000,000", "db_status": "Connected"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # INSECURE: Running on 0.0.0.0 is risky if not firewalled
    app.run(host='0.0.0.0', port=5000)