import subprocess
import time
import os
import signal
import sys

# Iniciar servidor
server_process = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8001"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

time.sleep(3) # Esperar a que inicie

# Ejecutar el test, pero apuntando al puerto 8001
import test_auth_endpoints
test_auth_endpoints.BASE_URL = "http://127.0.0.1:8001/api/v1/auth"
test_auth_endpoints.run_tests()

# Terminar el servidor
server_process.terminate()
stdout, stderr = server_process.communicate()

# Buscar errores 500 en stderr
if "Exception in ASGI application" in stderr or "500" in stderr or "Traceback" in stderr:
    print("\n--- ERROR TRACEBACK DEL SERVIDOR ---")
    print(stderr)
else:
    print("\nNo se encontraron tracebacks en el servidor.")
