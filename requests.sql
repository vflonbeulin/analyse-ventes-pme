-- a. un requête pour obtenir le chiffre d'affaires total
SELECT SUM(price * quantity) CA
FROM sale s
INNER JOIN product p ON s.product_ref = p.ref;

-- b. une requête pour obtenir les ventes par produit
SELECT product_name, SUM(quantity) total_sales_by_products
FROM sale s
INNER JOIN product p ON s.product_ref = p.ref
GROUP BY product_name;

-- c. une requête pour obtenir les ventes par région
SELECT city, SUM(quantity) total_sales_by_cities
FROM sale sa
INNER JOIN store st ON sa.store_id = st.id
GROUP BY city;