import subprocess
import time
import os
import signal
import sys
import urllib.request
import json
import sqlite3
import uuid

# Iniciar servidor
f_out = open("server.log", "w")
server = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8002"],
    stdout=f_out,
    stderr=subprocess.STDOUT,
    text=True
)

time.sleep(3) # Esperar a que inicie

unique_email = f"test_{uuid.uuid4().hex[:8]}@example.com"
password = "TestPassword123!"

def make_post(url, data):
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            return response.status, json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()

try:
    print("Testing /register...")
    make_post("http://127.0.0.1:8002/api/v1/auth/register", {"name": "Test", "email": unique_email, "password": password})
    
    print("Testing /login...")
    status, login_resp = make_post("http://127.0.0.1:8002/api/v1/auth/login", {"email": unique_email, "password": password})
    user_id = login_resp["user"]["id"]
    
    conn = sqlite3.connect('cimareviews.db')
    cursor = conn.cursor()
    cursor.execute("SELECT refresh_token FROM sessions WHERE user_id = ? ORDER BY created_at DESC LIMIT 1", (user_id,))
    refresh_token = cursor.fetchone()[0]
    conn.close()

    print("Testing /refresh...")
    status, refresh_resp = make_post("http://127.0.0.1:8002/api/v1/auth/refresh", {"refresh_token": refresh_token})
    print(f"Status code: {status}")

except Exception as e:
    print(f"Error: {e}")
finally:
    server.terminate()
    print("Done")
