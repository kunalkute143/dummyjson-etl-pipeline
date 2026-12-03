select * from products;

select * from users;

select * from carts;

SELECT COUNT(*) 
FROM products;

-- sql product analysis
SELECT product_title, product_price
FROM products
ORDER BY product_price DESC
LIMIT 10;

SELECT product_category, COUNT(*) AS total_products
FROM products
GROUP BY product_category
ORDER BY total_products DESC;

SELECT ROUND(AVG(product_price)::numeric, 2) AS average_price
FROM products;

SELECT product_title, product_stock
FROM products
WHERE product_stock < 20
ORDER BY product_stock;

--users analysis
SELECT user_city, COUNT(*) AS total_users
FROM users
GROUP BY user_city
ORDER BY total_users DESC;

--carts analysis
SELECT cart_id, cart_total_Quantity, cart_total
FROM carts
ORDER BY cart_total DESC
LIMIT 10;