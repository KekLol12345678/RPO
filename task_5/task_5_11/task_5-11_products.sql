-- 1. Товары категории «Электроника»
SELECT * FROM products WHERE category = 'Электроника';

-- 2. Категория «Одежда» и в названии есть «женские»
SELECT * FROM products WHERE category = 'Одежда' AND name LIKE '%женские%';

-- 3. Категория «Продукты» или «Книги»
SELECT * FROM products WHERE category IN ('Продукты', 'Книги');

-- 4. Все товары, кроме категории «Бытовая техника»
SELECT * FROM products WHERE category <> 'Бытовая техника';

-- 5. Одна из категорий: «Электроника», «Одежда», «Книги»
SELECT * FROM products WHERE category IN ('Электроника', 'Одежда', 'Книги');

-- 6. «Электроника» с «Samsung» в названии ИЛИ «Бытовая техника»
SELECT * FROM products
WHERE (category = 'Электроника' AND name LIKE '%Samsung%')
   OR category = 'Бытовая техника';

-- 7. Скобки важны: категория из списка, id 1–15, без «Samsung» ИЛИ «Книги»
SELECT * FROM products
WHERE (category IN ('Электроника', 'Одежда', 'Бытовая техника')
       AND id BETWEEN 1 AND 15
       AND name NOT LIKE '%Samsung%')
   OR category = 'Книги';