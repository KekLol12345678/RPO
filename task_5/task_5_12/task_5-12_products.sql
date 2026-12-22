-- 1. Количество товаров по категориям
SELECT category, COUNT(*)
FROM products
GROUP BY category;

-- Это не новая физическая таблица в базе — она существует только как результат запроса.

-- 2. Количество товаров по категориям, по убыванию количества
SELECT category, COUNT(*)
FROM products
GROUP BY category
ORDER BY COUNT(*) DESC;