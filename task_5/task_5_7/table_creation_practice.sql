-- Таблица товаров (products)
CREATE TABLE products (
    id SERIAL PRIMARY KEY,          -- Уникальный ID товара. SERIAL = автоинкремент (1, 2, 3...), PRIMARY KEY = уникальный и не NULL
    name VARCHAR(100) NOT NULL,     -- Название товара. Строка до 100 символов, обязательное поле (NOT NULL)
    category VARCHAR(50)            -- Категория товара. Строка до 50 символов, может быть пустой (NULL)
);

-- Таблица цен (prices) — одна цена привязана к одному товару
CREATE TABLE prices (
    id SERIAL PRIMARY KEY,                      -- Уникальный ID записи о цене
    product_id INTEGER REFERENCES products(id), -- Внешний ключ: ссылается на products.id. Так цена привязывается к товару
    price NUMERIC(10,2) NOT NULL,               -- Цена. Точное число: до 10 цифр всего, 2 после запятой (например, 12345678.90). Обязательное
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Дата и время создания записи. Если не указать — подставится текущее время
);

-- Таблица поставщиков (suppliers) — поставщик привязан к товару
CREATE TABLE suppliers (
    id SERIAL PRIMARY KEY,                      -- Уникальный ID поставщика
    name VARCHAR(100) NOT NULL,                 -- Название поставщика. Строка до 100 символов, обязательное
    product_id INTEGER REFERENCES products(id)  -- Внешний ключ: ссылается на products.id, связывает поставщика с товаром
);