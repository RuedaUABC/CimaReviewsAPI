-- =====================================================
-- CimaReviews Database Schema (SQLite)
-- Versión corregida - Sin CREATE FUNCTION
-- =====================================================

-- Habilitar claves foráneas
PRAGMA foreign_keys = ON;

-- =====================================================
-- ENUMERACIONES (como tablas)
-- =====================================================

CREATE TABLE IF NOT EXISTS roles (
    name TEXT PRIMARY KEY,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categories (
    name TEXT PRIMARY KEY,
    icon TEXT,
    color TEXT,
    display_order INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS report_status (
    status TEXT PRIMARY KEY,
    description TEXT
);

-- =====================================================
-- TABLAS PRINCIPALES
-- =====================================================

-- Usuarios
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    email TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    hashed_password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_active INTEGER DEFAULT 1,
    is_banned INTEGER DEFAULT 0,
    ban_reason TEXT,
    avatar_url TEXT,
    settings TEXT DEFAULT '{}'
);

-- Roles de usuarios
CREATE TABLE IF NOT EXISTS user_roles (
    user_id TEXT REFERENCES users(id) ON DELETE CASCADE,
    role_name TEXT REFERENCES roles(name) ON DELETE CASCADE,
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, role_name)
);

-- Negocios
CREATE TABLE IF NOT EXISTS businesses (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    name TEXT NOT NULL,
    slug TEXT UNIQUE NOT NULL,
    owner_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    address TEXT NOT NULL,
    phone TEXT,
    email TEXT,
    description TEXT,
    avg_rating REAL DEFAULT 0,
    review_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active INTEGER DEFAULT 1,
    is_verified INTEGER DEFAULT 0,
    social_links TEXT DEFAULT '{}',
    opening_hours TEXT DEFAULT '{}'
);

-- Índices
CREATE INDEX IF NOT EXISTS idx_businesses_coords ON businesses(latitude, longitude);
CREATE INDEX IF NOT EXISTS idx_businesses_slug ON businesses(slug);
CREATE INDEX IF NOT EXISTS idx_businesses_rating ON businesses(avg_rating DESC);

-- Categorías de negocios
CREATE TABLE IF NOT EXISTS business_categories (
    business_id TEXT REFERENCES businesses(id) ON DELETE CASCADE,
    category_name TEXT REFERENCES categories(name) ON DELETE CASCADE,
    PRIMARY KEY (business_id, category_name)
);

-- Productos
CREATE TABLE IF NOT EXISTS products (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    business_id TEXT NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    description TEXT,
    price REAL NOT NULL,
    image_url TEXT,
    is_available INTEGER DEFAULT 1,
    display_order INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reseñas
CREATE TABLE IF NOT EXISTS reviews (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    business_id TEXT NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_edited INTEGER DEFAULT 0,
    is_deleted INTEGER DEFAULT 0,
    helpful_count INTEGER DEFAULT 0,
    UNIQUE(business_id, user_id)
);

-- Imágenes de reseñas
CREATE TABLE IF NOT EXISTS review_images (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    review_id TEXT NOT NULL REFERENCES reviews(id) ON DELETE CASCADE,
    image_url TEXT NOT NULL,
    display_order INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reportes
CREATE TABLE IF NOT EXISTS reports (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    reason TEXT NOT NULL,
    reporter_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    reported_user_id TEXT REFERENCES users(id) ON DELETE CASCADE,
    business_id TEXT REFERENCES businesses(id) ON DELETE CASCADE,
    review_id TEXT REFERENCES reviews(id) ON DELETE CASCADE,
    status TEXT DEFAULT 'PENDING',
    resolution TEXT,
    resolved_by TEXT REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP,
    CHECK (
        (reported_user_id IS NOT NULL) OR
        (business_id IS NOT NULL) OR
        (review_id IS NOT NULL)
    )
);

-- Eventos
CREATE TABLE IF NOT EXISTS events (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    title TEXT NOT NULL,
    slug TEXT UNIQUE NOT NULL,
    description TEXT,
    start_date TIMESTAMP NOT NULL,
    end_date TIMESTAMP NOT NULL,
    created_by TEXT REFERENCES users(id) ON DELETE SET NULL,
    image_url TEXT,
    banner_url TEXT,
    location_name TEXT,
    latitude REAL,
    longitude REAL,
    is_active INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Participantes de eventos
CREATE TABLE IF NOT EXISTS event_businesses (
    event_id TEXT REFERENCES events(id) ON DELETE CASCADE,
    business_id TEXT REFERENCES businesses(id) ON DELETE CASCADE,
    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_confirmed INTEGER DEFAULT 0,
    PRIMARY KEY (event_id, business_id)
);

-- Sesiones (autenticación)
CREATE TABLE IF NOT EXISTS sessions (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token TEXT UNIQUE NOT NULL,
    refresh_token TEXT UNIQUE NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address TEXT,
    user_agent TEXT,
    is_revoked INTEGER DEFAULT 0
);

-- Notificaciones
CREATE TABLE IF NOT EXISTS notifications (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title TEXT NOT NULL,
    message TEXT NOT NULL,
    type TEXT,
    data TEXT DEFAULT '{}',
    is_read INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Auditoría
CREATE TABLE IF NOT EXISTS audit_logs (
    id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    user_id TEXT REFERENCES users(id) ON DELETE SET NULL,
    action TEXT NOT NULL,
    entity_type TEXT,
    entity_id TEXT,
    old_values TEXT,
    new_values TEXT,
    ip_address TEXT,
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- TRIGGERS
-- =====================================================

-- Actualizar updated_at en users
CREATE TRIGGER IF NOT EXISTS update_users_updated_at 
AFTER UPDATE ON users
BEGIN
    UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Actualizar updated_at en businesses
CREATE TRIGGER IF NOT EXISTS update_businesses_updated_at 
AFTER UPDATE ON businesses
BEGIN
    UPDATE businesses SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Actualizar updated_at en products
CREATE TRIGGER IF NOT EXISTS update_products_updated_at 
AFTER UPDATE ON products
BEGIN
    UPDATE products SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Actualizar updated_at en reviews
CREATE TRIGGER IF NOT EXISTS update_reviews_updated_at 
AFTER UPDATE ON reviews
BEGIN
    UPDATE reviews SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Actualizar updated_at en events
CREATE TRIGGER IF NOT EXISTS update_events_updated_at 
AFTER UPDATE ON events
BEGIN
    UPDATE events SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Actualizar avg_rating después de INSERT en reviews
CREATE TRIGGER IF NOT EXISTS update_business_rating_insert 
AFTER INSERT ON reviews
WHEN NEW.is_deleted = 0
BEGIN
    UPDATE businesses 
    SET 
        avg_rating = (
            SELECT COALESCE(AVG(rating), 0) 
            FROM reviews 
            WHERE business_id = NEW.business_id AND is_deleted = 0
        ),
        review_count = (
            SELECT COUNT(*) 
            FROM reviews 
            WHERE business_id = NEW.business_id AND is_deleted = 0
        )
    WHERE id = NEW.business_id;
END;

-- Actualizar avg_rating después de UPDATE en reviews
CREATE TRIGGER IF NOT EXISTS update_business_rating_update 
AFTER UPDATE ON reviews
WHEN NEW.is_deleted = 0
BEGIN
    UPDATE businesses 
    SET 
        avg_rating = (
            SELECT COALESCE(AVG(rating), 0) 
            FROM reviews 
            WHERE business_id = NEW.business_id AND is_deleted = 0
        ),
        review_count = (
            SELECT COUNT(*) 
            FROM reviews 
            WHERE business_id = NEW.business_id AND is_deleted = 0
        )
    WHERE id = NEW.business_id;
END;

-- Actualizar avg_rating después de DELETE en reviews
CREATE TRIGGER IF NOT EXISTS update_business_rating_delete 
AFTER DELETE ON reviews
BEGIN
    UPDATE businesses 
    SET 
        avg_rating = (
            SELECT COALESCE(AVG(rating), 0) 
            FROM reviews 
            WHERE business_id = OLD.business_id AND is_deleted = 0
        ),
        review_count = (
            SELECT COUNT(*) 
            FROM reviews 
            WHERE business_id = OLD.business_id AND is_deleted = 0
        )
    WHERE id = OLD.business_id;
END;

-- Generar slug para businesses (usando un trigger con REPLACE simple)
CREATE TRIGGER IF NOT EXISTS generate_business_slug 
BEFORE INSERT ON businesses
WHEN NEW.slug IS NULL OR NEW.slug = ''
BEGIN
    UPDATE businesses 
    SET slug = LOWER(REPLACE(REPLACE(REPLACE(NEW.name, ' ', '-'), 'á', 'a'), 'é', 'e'))
    WHERE id = NEW.id;
END;

-- =====================================================
-- VISTAS
-- =====================================================

-- Vista de negocios activos
CREATE VIEW IF NOT EXISTS businesses_active AS
SELECT 
    b.*,
    (SELECT COUNT(*) FROM reviews WHERE business_id = b.id AND is_deleted = 0) as total_reviews
FROM businesses b
WHERE b.is_active = 1;

-- Vista de reseñas con información de usuario
CREATE VIEW IF NOT EXISTS reviews_with_users AS
SELECT 
    r.*,
    u.name AS user_name,
    u.avatar_url AS user_avatar
FROM reviews r
JOIN users u ON r.user_id = u.id
WHERE r.is_deleted = 0;

-- =====================================================
-- DATOS INICIALES
-- =====================================================

-- Insertar roles
INSERT OR IGNORE INTO roles (name, description) VALUES
    ('ADMIN', 'Administrador del sistema'),
    ('MODERATOR', 'Moderador de contenido'),
    ('SELLER', 'Dueño de negocio'),
    ('CUSTOMER', 'Cliente regular');

-- Insertar estados de reporte
INSERT OR IGNORE INTO report_status (status, description) VALUES
    ('PENDING', 'Pendiente de revisión'),
    ('REVIEWED', 'En revisión'),
    ('RESOLVED', 'Resuelto'),
    ('REJECTED', 'Rechazado');

-- Insertar categorías
INSERT OR IGNORE INTO categories (name, icon, color, display_order) VALUES
    ('VEGANO', '🌱', '#4CAF50', 1),
    ('CAFETERIA', '☕', '#795548', 2),
    ('ASIATICA', '🥢', '#FF5722', 3),
    ('RAMEN', '🍜', '#FF9800', 4),
    ('MEXICANA', '🌮', '#E91E63', 5),
    ('DESAYUNOS', '🍳', '#FFC107', 6),
    ('PANADERIA', '🥖', '#8D6E63', 7),
    ('SUSHI', '🍣', '#009688', 8),
    ('PIZZA', '🍕', '#F44336', 9),
    ('HAMBURGUESAS', '🍔', '#FF6F00', 10),
    ('TACOS', '🌮', '#D32F2F', 11),
    ('ITALIANA', '🍝', '#1565C0', 12),
    ('ENSALADAS', '🥗', '#8BC34A', 13),
    ('POSTRES', '🍰', '#E91E63', 14);

-- =====================================================
-- ÍNDICES ADICIONALES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_reviews_business_id ON reviews(business_id);
CREATE INDEX IF NOT EXISTS idx_reviews_user_id ON reviews(user_id);
CREATE INDEX IF NOT EXISTS idx_reviews_rating ON reviews(rating);
CREATE INDEX IF NOT EXISTS idx_reviews_created_at ON reviews(created_at);
CREATE INDEX IF NOT EXISTS idx_products_business_id ON products(business_id);
CREATE INDEX IF NOT EXISTS idx_reports_status ON reports(status);
CREATE INDEX IF NOT EXISTS idx_reports_created_at ON reports(created_at);
CREATE INDEX IF NOT EXISTS idx_events_start_date ON events(start_date);
CREATE INDEX IF NOT EXISTS idx_events_end_date ON events(end_date);
CREATE INDEX IF NOT EXISTS idx_sessions_token ON sessions(token);
CREATE INDEX IF NOT EXISTS idx_sessions_user_id ON sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_sessions_expires_at ON sessions(expires_at);
CREATE INDEX IF NOT EXISTS idx_notifications_user_id ON notifications(user_id);
CREATE INDEX IF NOT EXISTS idx_notifications_is_read ON notifications(is_read);
CREATE INDEX IF NOT EXISTS idx_audit_logs_user_id ON audit_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_audit_logs_created_at ON audit_logs(created_at);