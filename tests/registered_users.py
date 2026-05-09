"""
Usuarios predefinidos para pruebas.
"""

ADMIN_USER = {
    "id": "11111111111111111111111111111111",
    "name": "Administrador",
    "email": "admin@cimareviews.com",
    "password": "admin123"
}

DEMO_USER = {
    "id": "22222222222222222222222222222222",
    "name": "Usuario Demo",
    "email": "demo@cimareviews.com",
    "password": "demo123"
}

# Usuarios adicionales para pruebas de concurrencia o variedad
TEST_USERS = [
    {"id": "44444444444444444444444444444444", "name": "User One", "email": "user1@test.com", "password": "password123"},
    {"id": "55555555555555555555555555555555", "name": "User Two", "email": "user2@test.com", "password": "password123"},
    {"id": "66666666666666666666666666666666", "name": "User Three", "email": "user3@test.com", "password": "password123"},
]
