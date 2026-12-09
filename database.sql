CREATE DATABASE IF NOT EXISTS python_backend;

USE python_backend;

CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100),
    salary INT
);