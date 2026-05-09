import sqlite3
import json
import os
from contextlib import contextmanager
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any
from math import radians, sin, cos, sqrt, atan2

# Ruta de la base de datos
DB_PATH = Path(__file__).parent.parent / "cimareviews.db"
SCHEMA_PATH = Path(__file__).parent / "schema_sqlite.sql"

def distance_haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calcular distancia entre dos puntos en km (Haversine)"""
    R = 6371  # Radio de la Tierra en km
    
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    
    return R * c

def get_db_connection():
    """Obtener conexión a SQLite con soporte para JSON"""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    
    # Habilitar claves foráneas
    conn.execute("PRAGMA foreign_keys = ON")
    
    return conn

@contextmanager
def get_db_cursor():
    """Context manager para operaciones de base de datos"""
    conn = get_db_connection()
    try:
        yield conn.cursor()
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_database():
    """Inicializar la base de datos (elimina y recrea si existe)"""
    # Eliminar base de datos existente
    if DB_PATH.exists():
        print(f"⏳ Eliminando base de datos existente...")
        DB_PATH.unlink()
    
    if not SCHEMA_PATH.exists():
        print(f"❌ Schema no encontrado en {SCHEMA_PATH}")
        return False
    
    print(f"📦 Creando base de datos en {DB_PATH}...")
    
    try:
        with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
            schema = f.read()
        
        # Ejecutar schema completo
        conn = get_db_connection()
        conn.executescript(schema)
        conn.close()
        
        print(f"✅ Base de datos creada exitosamente!")
        
        # Verificar tablas creadas
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print(f"📋 Tablas creadas: {len(tables)}")
        conn.close()
        
        return True
    except Exception as e:
        print(f"❌ Error creando base de datos: {e}")
        return False

def find_nearby_businesses(lat: float, lng: float, radius_km: float = 5) -> List[Dict]:
    """Buscar negocios cercanos calculando distancia en Python"""
    with get_db_cursor() as cur:
        cur.execute("""
            SELECT 
                id, name, slug, avg_rating, review_count,
                latitude, longitude, address, phone, description
            FROM businesses_active
            WHERE is_active = 1
        """)
        
        businesses = [dict(row) for row in cur.fetchall()]
        
        # Calcular distancia en Python
        for business in businesses:
            business['distance_km'] = distance_haversine(
                lat, lng,
                business['latitude'], business['longitude']
            )
        
        # Filtrar por radio y ordenar
        filtered = [b for b in businesses if b['distance_km'] <= radius_km]
        filtered.sort(key=lambda x: x['distance_km'])
        
        return filtered

def get_business_detail(business_id: str) -> Optional[Dict]:
    """Obtener detalle completo de un negocio"""
    with get_db_cursor() as cur:
        # Negocio
        cur.execute("""
            SELECT * FROM businesses WHERE id = ? AND is_active = 1
        """, (business_id,))
        business = cur.fetchone()
        
        if not business:
            return None
        
        result = dict(business)
        
        # Categorías
        cur.execute("""
            SELECT category_name FROM business_categories WHERE business_id = ?
        """, (business_id,))
        result['categories'] = [row[0] for row in cur.fetchall()]
        
        # Productos
        cur.execute("""
            SELECT id, name, description, price, image_url, is_available
            FROM products WHERE business_id = ? AND is_available = 1
            ORDER BY display_order
        """, (business_id,))
        result['products'] = [dict(row) for row in cur.fetchall()]
        
        # Reseñas recientes
        cur.execute("""
            SELECT r.*, u.name as user_name, u.avatar_url
            FROM reviews_with_users r
            WHERE r.business_id = ? AND r.is_deleted = 0
            ORDER BY r.created_at DESC
            LIMIT 10
        """, (business_id,))
        result['reviews'] = [dict(row) for row in cur.fetchall()]
        
        return result

def get_user_by_email(email: str) -> Optional[Dict]:
    """Obtener usuario por email"""
    with get_db_cursor() as cur:
        cur.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cur.fetchone()
        if not user:
            return None
        result = dict(user)
        cur.execute("SELECT role_name FROM user_roles WHERE user_id = ?", (result['id'],))
        result['roles'] = [row[0] for row in cur.fetchall()]
        return result

def get_user_by_id(user_id: str) -> Optional[Dict]:
    """Obtener usuario por id"""
    with get_db_cursor() as cur:
        cur.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = cur.fetchone()
        if not user:
            return None
        result = dict(user)
        cur.execute("SELECT role_name FROM user_roles WHERE user_id = ?", (user_id,))
        result['roles'] = [row[0] for row in cur.fetchall()]
        return result

def create_user(name: str, email: str, hashed_password: str) -> str:
    """Crear nuevo usuario"""
    import uuid
    user_id = str(uuid.uuid4().hex[:32])
    
    with get_db_cursor() as cur:
        cur.execute("""
            INSERT INTO users (id, name, email, hashed_password)
            VALUES (?, ?, ?, ?)
        """, (user_id, name, email, hashed_password))
        
        # Asignar rol CUSTOMER por defecto
        cur.execute("""
            INSERT INTO user_roles (user_id, role_name)
            VALUES (?, ?)
        """, (user_id, 'CUSTOMER'))
        
        return user_id

def create_session(user_id: str, token: str, refresh_token: str, expires_at: datetime, ip: str = None, user_agent: str = None):
    """Crear sesión de usuario"""
    import uuid
    session_id = str(uuid.uuid4().hex[:32])
    
    with get_db_cursor() as cur:
        cur.execute("""
            INSERT INTO sessions (id, user_id, token, refresh_token, expires_at, ip_address, user_agent)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (session_id, user_id, token, refresh_token, expires_at.isoformat(), ip, user_agent))

# Ejecutar solo si se llama directamente
if __name__ == "__main__":
    init_database()