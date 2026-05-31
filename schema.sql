-- SUPPLIERS
CREATE TABLE suppliers (
    supplier_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    contact_info VARCHAR(100)
);

-- CATEGORIES
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);

-- PRODUCTS
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    price NUMERIC,
    supplier_id INT REFERENCES suppliers(supplier_id),
    category_id INT REFERENCES categories(category_id)
);

-- SAMPLE DATA
INSERT INTO suppliers (name, contact_info)
VALUES 
('Jtraders', '9988776655'),
('ABC Supplies', '9876543210');

INSERT INTO categories (name)
VALUES 
('Electronics'),
('Furniture');

INSERT INTO products (name, price, supplier_id, category_id)
VALUES 
('Laptop', 50000, 1, 1),
('Chair', 2000, 2, 2);

-- JOIN QUERY
SELECT 
    p.name AS product_name,
    p.price,
    s.name AS supplier_name,
    c.category_name AS category_name
FROM products p
JOIN suppliers s ON p.supplier_id = s.supplier_id
JOIN categories c ON p.category_id = c.category_id;