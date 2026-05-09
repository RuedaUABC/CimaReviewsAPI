import urllib.request
import urllib.error
import json
import uuid

BASE_URL = "http://127.0.0.1:8000/api/v1/auth"

def make_request(endpoint, method="POST", data=None, headers=None):
    url = f"{BASE_URL}{endpoint}"
    if headers is None:
        headers = {}
    headers["Content-Type"] = "application/json"
    
    req_data = json.dumps(data).encode("utf-8") if data else None
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req) as response:
            return response.status, json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        try:
            return e.code, json.loads(error_body)
        except json.JSONDecodeError:
            return e.code, error_body
    except Exception as e:
        return 0, str(e)

def run_tests():
    print("Iniciando pruebas de los endpoints de autenticación...")
    
    # Generate random email to avoid duplicate errors on subsequent runs
    unique_email = f"test_{uuid.uuid4().hex[:8]}@example.com"
    password = "TestPassword123!"
    
    # 1. REGISTER
    print(f"\n1. Probando POST /register con {unique_email}...")
    reg_data = {
        "name": "Prueba Usuario",
        "email": unique_email,
        "password": password
    }
    status, response = make_request("/register", data=reg_data)
    print(f"Status: {status}")
    print(f"Response: {response}")
    if status != 201:
        print("[FAIL] FALLO EL REGISTRO")
        return
    print("[OK] REGISTRO EXITOSO")
    
    # 2. LOGIN
    print("\n2. Probando POST /login...")
    login_data = {
        "email": unique_email,
        "password": password
    }
    status, response = make_request("/login", data=login_data)
    print(f"Status: {status}")
    print(f"Response: {response}")
    if status != 200 or "token" not in response:
        print("[FAIL] FALLO EL LOGIN")
        return
    
    access_token = response["token"]
    # En la base de datos se guarda un refresh_token,
    # necesito recuperar el refresh token desde SQLite ya que el endpoint /login devuelve solo `token` (access token) según el esquema
    # Oh wait! Our login endpoint returns token and user. Refresh uses `refresh_token` from request.
    # We should fetch refresh_token directly from DB for test if it's not returned.
    print("[OK] LOGIN EXITOSO")
    
    # Let's get refresh token from DB for the next test
    import sqlite3
    conn = sqlite3.connect('cimareviews.db')
    cursor = conn.cursor()
    cursor.execute("SELECT refresh_token FROM sessions WHERE user_id = ?", (response["user"]["id"],))
    refresh_token = cursor.fetchone()[0]
    conn.close()

    # 3. REFRESH
    print("\n3. Probando POST /refresh...")
    refresh_data = {
        "refresh_token": refresh_token
    }
    status, response = make_request("/refresh", data=refresh_data)
    print(f"Status: {status}")
    print(f"Response: {response}")
    if status != 200 or "token" not in response:
        print("[FAIL] FALLO EL REFRESH")
        return
    new_access_token = response["token"]
    print("[OK] REFRESH EXITOSO")
    
    # 4. CHANGE-PASSWORD
    print("\n4. Probando POST /change-password...")
    headers = {"Authorization": f"Bearer {new_access_token}"}
    status, response = make_request("/change-password", headers=headers)
    print(f"Status: {status}")
    print(f"Response: {response}")
    if status != 200:
        print("[FAIL] FALLO EL CHANGE-PASSWORD")
        return
    print("[OK] CHANGE-PASSWORD EXITOSO")
    
    # 5. FORGOT-PASSWORD
    print("\n5. Probando POST /forgot-password...")
    status, response = make_request("/forgot-password")
    print(f"Status: {status}")
    print(f"Response: {response}")
    if status != 200:
        print("[FAIL] FALLO EL FORGOT-PASSWORD")
        return
    print("[OK] FORGOT-PASSWORD EXITOSO")

    # 6. LOGOUT
    print("\n6. Probando POST /logout...")
    headers = {"Authorization": f"Bearer {new_access_token}"}
    status, response = make_request("/logout", headers=headers)
    print(f"Status: {status}")
    print(f"Response: {response}")
    if status != 200:
        print("[FAIL] FALLO EL LOGOUT")
        return
    print("[OK] LOGOUT EXITOSO")

    print("\n[OK] TODAS LAS PRUEBAS PASARON CORRECTAMENTE")

if __name__ == "__main__":
    run_tests()
