-- Project 3: The Data Warehouse
-- Inserts dummy records into the Interns table to test data persistence

INSERT INTO Interns (Name, Role, Email) VALUES
    ('John Doe', 'Cloud Engineer Intern', 'jdoe@decodelabs.com'),
    ('Jane Smith', 'DevOps Intern', 'jsmith@decodelabs.com'),
    ('Conan O''Leary', 'Backend Intern', 'coleary@decodelabs.com');

-- Verification query
SELECT * FROM Interns;
