-- Project 3: The Data Warehouse
-- Creates the Interns table inside the RDS MySQL database

CREATE TABLE Interns (
    InternID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    Role VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL
);
