-- =====================================================
-- Datos de prueba para SQLite
-- =====================================================

-- Usuario admin (contraseña: admin123)
INSERT OR IGNORE INTO users (id, email, name, hashed_password, is_active) VALUES (
    '11111111111111111111111111111111',
    'admin@cimareviews.com',
    'Administrador',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewKyV9Z7gJHcQKqK',
    1
);

-- Asignar rol admin
INSERT OR IGNORE INTO user_roles (user_id, role_name) VALUES
    ('11111111111111111111111111111111', 'ADMIN');

-- Usuario demo (contraseña: demo123)
INSERT OR IGNORE INTO users (id, email, name, hashed_password, is_active) VALUES (
    '22222222222222222222222222222222',
    'demo@cimareviews.com',
    'Usuario Demo',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewKyV9Z7gJHcQKqK',
    1
);

-- Negocio ejemplo
INSERT OR IGNORE INTO businesses (
    id, name, slug, owner_id, latitude, longitude, 
    address, phone, avg_rating, review_count
) VALUES (
    '33333333333333333333333333333333',
    'Taquería El Buen Sazón',
    'taqueria-el-buen-sazon',
    '22222222222222222222222222222222',
    20.659698, -103.349609,
    'Av. Chapultepec 123, Guadalajara, Jalisco',
    '+523312345678',
    4.8,
    5
);

-- Categorías del negocio
INSERT OR IGNORE INTO business_categories (business_id, category_name) VALUES
    ('33333333333333333333333333333333', 'TACOS'),
    ('33333333333333333333333333333333', 'MEXICANA');

-- Productos
INSERT OR IGNORE INTO products (id, business_id, name, price, description) VALUES
    ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '33333333333333333333333333333333', 'Taco al pastor', 2.50, 'Con piña, cilantro y cebolla'),
    ('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', '33333333333333333333333333333333', 'Taco de suadero', 2.50, 'Crujiente y jugoso'),
    ('cccccccccccccccccccccccccccccccc', '33333333333333333333333333333333', 'Taco de carnitas', 2.50, 'Estilo Michoacán');

-- Reseñas de ejemplo
INSERT OR IGNORE INTO reviews (id, business_id, user_id, rating, comment) VALUES
    ('dddddddddddddddddddddddddddddddd', '33333333333333333333333333333333', '22222222222222222222222222222222', 5, 'Excelente sabor, muy recomendable'),
    ('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee', '33333333333333333333333333333333', '11111111111111111111111111111111', 4, 'Buen precio y calidad');