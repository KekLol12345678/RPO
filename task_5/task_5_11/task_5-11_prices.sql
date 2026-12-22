-- 1. Цена от 1000 до 50000 включительно
SELECT * FROM prices WHERE price BETWEEN 1000 AND 50000;

-- 2. Цена 500–70000 И product_id <= 5
SELECT * FROM prices
WHERE price BETWEEN 500 AND 70000
  AND product_id <= 5;

-- 3. Цена меньше 100 ИЛИ в диапазоне 60000–70000
SELECT * FROM prices
WHERE price < 100
   OR price BETWEEN 60000 AND 70000;