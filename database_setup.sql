/*
  SQL Commands to Set Up Database for Flask Attendance System
  Execute these commands in MySQL Workbench or command line
*/

-- Step 1: Create the database
CREATE DATABASE IF NOT EXISTS attendance_db;

-- Step 2: Use the database
USE attendance_db;

-- Step 3: Create users table
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Step 4: Create attendance table
CREATE TABLE IF NOT EXISTS attendance (
    id INT PRIMARY KEY AUTO_INCREMENT,
    class_name VARCHAR(100) NOT NULL,
    rolls TEXT NOT NULL,
    email VARCHAR(100) NOT NULL,
    timestamp DATETIME NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Step 5: Insert sample user (optional - for testing)
INSERT INTO users (username, password) VALUES ('admin', 'admin123');
INSERT INTO users (username, password) VALUES ('teacher1', 'pass123');

-- Step 6: Verify tables were created
SHOW TABLES;

-- Step 7: View table structure
DESC users;
DESC attendance;

-- Step 8: View sample data (after running the application)
-- SELECT * FROM users;
-- SELECT * FROM attendance;
