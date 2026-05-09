-- =====================================================
-- Datos de prueba para SQLite (Actualizado)
-- =====================================================

-- Usuario admin (contraseña: admin123)
INSERT OR REPLACE INTO users (id, email, name, hashed_password, is_active) VALUES (
    '11111111111111111111111111111111',
    'admin@cimareviews.com',
    'Administrador',
    '$2b$12$vPYT5Mh7juBskgrMQovLsOfF7M9q68q5jcM9vo9cmoDkwaOjSs/vW',
    1
);

-- Asignar rol admin
INSERT OR IGNORE INTO user_roles (user_id, role_name) VALUES
    ('11111111111111111111111111111111', 'ADMIN');

-- Usuario demo (contraseña: demo123)
INSERT OR REPLACE INTO users (id, email, name, hashed_password, is_active) VALUES (
    '22222222222222222222222222222222',
    'demo@cimareviews.com',
    'Usuario Demo',
    '$2b$12$Z13ig76K8tpVPWMUJCKwSufljUplO3Hfr0s2E.bSU23WFP951ufxu',
    1
);

-- Asignar rol customer al demo
INSERT OR IGNORE INTO user_roles (user_id, role_name) VALUES
    ('22222222222222222222222222222222', 'CUSTOMER');

-- Usuarios adicionales (contraseña: password123)
INSERT OR REPLACE INTO users (id, email, name, hashed_password, is_active) VALUES 
    ('44444444444444444444444444444444', 'user1@test.com', 'User One', '$2b$12$PC8/WnC1Xhvwwk6XHxnWh.pGg11k87rGCdDyWRdoP6lRiAd.cDYU6', 1),
    ('55555555555555555555555555555555', 'user2@test.com', 'User Two', '$2b$12$PC8/WnC1Xhvwwk6XHxnWh.pGg11k87rGCdDyWRdoP6lRiAd.cDYU6', 1),
    ('66666666666666666666666666666666', 'user3@test.com', 'User Three', '$2b$12$PC8/WnC1Xhvwwk6XHxnWh.pGg11k87rGCdDyWRdoP6lRiAd.cDYU6', 1);

-- Asignar roles a usuarios adicionales
INSERT OR IGNORE INTO user_roles (user_id, role_name) VALUES
    ('44444444444444444444444444444444', 'CUSTOMER'),
    ('55555555555555555555555555555555', 'CUSTOMER'),
    ('66666666666666666666666666666666', 'CUSTOMER');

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