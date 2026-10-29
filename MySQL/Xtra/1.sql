
------------- Extraaaaaaaa ------------------------

-------------------- >>>> Table Stock
CREATE TABLE stock (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    price DECIMAL(10, 2) NOT NULL,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

INSERT INTO stock (product_name, quantity, price) VALUES
('Wireless Mouse', 15, 25.50),
('Mechanical Keyboard', 8, 89.99),
('27-inch 4K Monitor', 4, 349.00),
('USB-C Charging Cable', 50, 12.99),
('Bluetooth Headphones', 0, 59.99),
('Gaming Laptop', 3, 1199.99),
('External Hard Drive 2TB', 12, 75.00),
('Webcam 1080p', 0, 45.00),
('Smartphone Stand', 22, 15.49),
('Ergonomic Office Chair', 6, 210.00);

select * from stock;

-------------------- >>>> Table Inventory

CREATE TABLE inventory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    stock INT NOT NULL DEFAULT 0
);

INSERT INTO inventory (product_name, stock) VALUES
('Item A - High Stock', 25),  -- Expected output: 'In Stock' (> 10)
('Item B - Low Stock', 4),    -- Expected output: 'Low Stock' (> 0 and <= 10)
('Item C - No Stock', 0); 


------------------------------------------------------------------

SELECT 
    product_name,
    quantity,
    price,
    -- Simple binary check using IF()
    IF(quantity > 0, 'In Stock', 'Out of Stock') AS Availability,
    
    -- Multi-condition categorization using CASE
    CASE 
        WHEN quantity = 0 THEN 'Restock Immediately'
        WHEN quantity <= 5 THEN 'Low Stock Warning'
        ELSE 'Healthy Stock'
    END AS stock_status
FROM stock;

select * from inventory;
------------------------------------------------------------

DELIMITER //
CREATE PROCEDURE CheckStockDirect(IN productId INT)
BEGIN
    DECLARE stockCount INT;
    DECLARE calculatedStatus VARCHAR(50);
    
    -- 1. Get the stock count
    SELECT stock INTO stockCount FROM inventory WHERE id = productId;
    
    -- 2. Evaluate the logic
    IF stockCount > 10 THEN
        SET calculatedStatus = 'In Stock';
    ELSEIF stockCount > 0 THEN
        SET calculatedStatus = 'Low Stock';
    ELSE
        SET calculatedStatus = 'Out of Stock';
    END IF;

    -- 3. Directly output the results as a single table grid
    SELECT 
        id AS product_id, 
        product_name, 
        stockCount AS stock_count, 
        calculatedStatus AS status 
    FROM inventory 
    WHERE id = productId;
    
END //
DELIMITER ;

CALL CheckStockDirect(2);



