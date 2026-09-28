CREATE TABLE Employeeemployee (
    emp_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_name VARCHAR(50) NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10, 2),
    hire_date DATE
);

select * from employee;

INSERT INTO employee (first_name, last_name, department, salary, hire_date) VALUES
('Arjun', 'Sharma', 'IT', 85000.00, '2023-03-15'),
('Priya', 'Patel', 'HR', 62000.00, '2022-08-21'),
('Rohan', 'Verma', 'Finance', 95000.00, '2021-11-01'),
('Ananya', 'Iyer', 'Marketing', 58000.00, '2024-01-10'),
('Amit', 'Singh', 'IT', 78000.00, '2023-06-19'),
('Sneha', 'Reddy', 'Finance', 91000.00, '2020-05-14'),
('Vikram', 'Joshi', 'Operations', 54000.00, '2025-02-28'),
('Meera', 'Nair', 'HR', 65000.00, '2021-04-12'),
('Kabir', 'Gupta', 'Marketing', 60000.00, '2023-09-05'),
('Diya', 'Choudhury', 'IT', 82000.00, '2024-07-22');


-- SELECT * FROM emp;


-- SELECT first_name, last_name, salary 
-- FROM employee 
-- WHERE department ='IT' and salary >60000;
commit;
