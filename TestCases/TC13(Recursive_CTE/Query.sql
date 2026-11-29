CREATE TABLE employees (
    employee_id INT PRIMARY KEY primary key,
    employee_name VARCHAR(100),
    Department VARCHAR(100),
    manager_id INT,
    FOREIGN KEY (manager_id)
    REFERENCES employees(employee_id)
);

desc employees;

INSERT INTO employees VALUES
(1, 'Rajesh', 'CEO', NULL),
(2, 'Amit', 'IT Manager', 1),
(3, 'Priya', 'HR Manager', 1),
(4, 'Rahul', 'Team Leader', 2),
(5, 'Sneha', 'Developer', 4),
(6, 'Karan', 'Developer', 4),
(7, 'Neha', 'HR Executive', 3),
(8, 'Arjun', 'Senior Developer', 2);

Select * from employees;


--
SELECT
    e.employee_id,
    e.employee_name,
    e.department,
    e.manager_id,
    m.employee_name AS manager_name
FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.employee_id
ORDER BY e.employee_id;



--  Recursive 

WITH RECURSIVE EmployeeHierarchy AS (

    -- Anchor: Start with CEO
    SELECT
        employee_id,
        employee_name,
        department,
        manager_id,
        1 AS level

    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    -- Recursive part
    SELECT
        e.employee_id,
        e.employee_name,
        e.department,
        e.manager_id,
        eh.level + 1

    FROM employees e

    INNER JOIN EmployeeHierarchy eh
        ON e.manager_id = eh.employee_id
)
SELECT *
FROM EmployeeHierarchy
ORDER BY level, employee_id;


-- Find all employees reporting to a particular manager
-- Example: Find all employees under Amit (employee ID 2),
--  including employees reporting indirectly through Rahul.

WITH RECURSIVE EmployeeHierarchy AS (

    SELECT
        employee_id,
        employee_name,
        department,
        manager_id
    FROM employees
    WHERE employee_id = 2

    UNION ALL

    SELECT
        e.employee_id,
        e.employee_name,
        e.department,
        e.manager_id
    FROM employees e
    INNER JOIN EmployeeHierarchy eh
        ON e.manager_id = eh.employee_id
)
SELECT *
FROM EmployeeHierarchy
WHERE employee_id <> 2;

-- Find the manager of each employee (upward hierarchy) 

WITH RECURSIVE ManagerHierarchy AS (

    SELECT
        employee_id,
        employee_name,
        manager_id,
        1 AS level
    FROM employees
    WHERE employee_id = 5

    UNION ALL

    SELECT
        e.employee_id,
        e.employee_name,
        e.manager_id,
        mh.level + 1
    FROM employees e
    INNER JOIN ManagerHierarchy mh
        ON e.employee_id = mh.manager_id
)
SELECT *
FROM ManagerHierarchy;