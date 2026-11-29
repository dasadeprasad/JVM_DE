
-- calculate monthly sales for each product.
SELECT
    p.product_name,
    SUM(CASE
        WHEN MONTH(s.sale_date) = 1
        THEN s.amount ELSE 0
    END) AS January,
    SUM(CASE
        WHEN MONTH(s.sale_date) = 2
        THEN s.amount ELSE 0
    END) AS February,
    SUM(CASE
        WHEN MONTH(s.sale_date) = 3
        THEN s.amount ELSE 0
    END) AS March
FROM sales s
INNER JOIN products p
    ON s.product_id = p.product_id
WHERE YEAR(s.sale_date) = 2024
GROUP BY p.product_name;


-- Calculate monthly sales by category.

SELECT
    p.category,
    SUM(CASE
        WHEN MONTH(s.sale_date) = 1
        THEN s.amount ELSE 0
    END) AS January,
    SUM(CASE
        WHEN MONTH(s.sale_date) = 2
        THEN s.amount ELSE 0
    END) AS February,
    SUM(CASE
        WHEN MONTH(s.sale_date) = 3
        THEN s.amount ELSE 0
    END) AS March,
    SUM(s.amount) AS Total_Sales
FROM sales s
INNER JOIN products p
    ON s.product_id = p.product_id
WHERE YEAR(s.sale_date) = 2024
GROUP BY p.category;


-- Task 3: Display products sold in each category.

SELECT
    p.category,

    GROUP_CONCAT(
        DISTINCT p.product_name
        ORDER BY p.product_name
        SEPARATOR ', '
    ) AS Products

FROM sales s

INNER JOIN products p
    ON s.product_id = p.product_id

GROUP BY p.category;


-- Task 4: Calculate monthly quantity and revenue by category.
SELECT
    p.category,

    SUM(CASE
        WHEN MONTH(s.sale_date) = 1
        THEN s.qty ELSE 0
    END) AS Jan_Quantity,

    SUM(CASE
        WHEN MONTH(s.sale_date) = 1
        THEN s.amount ELSE 0
    END) AS Jan_Revenue,

    SUM(CASE
        WHEN MONTH(s.sale_date) = 2
        THEN s.qty ELSE 0
    END) AS Feb_Quantity,

    SUM(CASE
        WHEN MONTH(s.sale_date) = 2
        THEN s.amount ELSE 0
    END) AS Feb_Revenue
FROM sales s
JOIN products p
    ON s.product_id = p.product_id
WHERE YEAR(s.sale_date) = 2024
GROUP BY p.category
ORDER BY p.category;
