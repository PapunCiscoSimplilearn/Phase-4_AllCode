CREATE DATABASE company_db;

USE company_db;

CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL,
    location VARCHAR(100)
);

CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(100) NOT NULL,
    salary DECIMAL(10,2) NOT NULL,
    dept_id INT,
    manager_id INT,
    joining_date DATE,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id),
    FOREIGN KEY (manager_id) REFERENCES employees(emp_id)
);

CREATE TABLE projects (
    project_id INT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    budget DECIMAL(12,2)
);

CREATE TABLE employee_projects (
    emp_id INT,
    project_id INT,
    assigned_date DATE,
    hours_worked INT DEFAULT 0,
    PRIMARY KEY (emp_id, project_id),
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

INSERT INTO departments VALUES
(10, 'IT', 'Bangalore'),
(20, 'HR', 'Mumbai'),
(30, 'Finance', 'Delhi'),
(40, 'Sales', 'Pune'),
(50, 'Research', 'Hyderabad');

INSERT INTO employees VALUES
(101, 'Rahul', 120000, 10, NULL, '2020-01-10'),
(103, 'Priya', 90000, 20, NULL, '2021-03-15'),
(105, 'Ravi', 110000, 30, NULL, '2019-06-20');

INSERT INTO employees VALUES
(102, 'Amit', 75000, 10, 101, '2023-02-01'),
(104, 'Neha', 60000, 20, 103, '2024-01-10'),
(106, 'Karan', 85000, 10, 101, '2022-08-15'),
(107, 'Anjali', 70000, 30, 105, '2023-09-01'),
(108, 'Vijay', 65000, 40, NULL, '2024-05-01'),
(109, 'Sneha', 55000, NULL, NULL, '2025-01-01');

INSERT INTO projects VALUES
(1001, 'NetPulse', 500000),
(1002, 'Banking Platform', 800000),
(1003, 'HR Portal', 300000),
(1004, 'Analytics Dashboard', 600000),
(1005, 'AI Research', 900000);

INSERT INTO employee_projects VALUES
(101, 1001, '2025-01-01', 120),
(102, 1001, '2025-01-01', 160),
(102, 1002, '2025-02-01', 80),
(103, 1003, '2025-01-10', 100),
(104, 1003, '2025-01-10', 140),
(105, 1002, '2025-02-01', 110),
(106, 1001, '2025-01-15', 150),
(106, 1004, '2025-03-01', 90),
(107, 1004, '2025-03-01', 130);

SHOW TABLES;

SELECT * FROM employees;
SELECT * FROM departments;
SELECT * FROM projects;
SELECT * FROM employee_projects;