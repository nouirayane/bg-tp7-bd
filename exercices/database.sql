-- Exo 4 : creation de la base (slides 36-39)
CREATE DATABASE db_persons;

-- Exo 5 : lister les bases
SHOW DATABASES;

-- Exo 6 : creation de la table person (slides 36-39)
USE db_persons;
CREATE TABLE person (id INT PRIMARY KEY,
                     nom VARCHAR(20),
                     prenom VARCHAR(20),
                     points FLOAT);

-- Exo 7 : lister les tables
SHOW TABLES;
USE world;
SHOW TABLES;

-- Exo 8 : lecture d'une table (slides 41-43)
SELECT * FROM city;
SELECT * FROM city LIMIT 5;
SELECT name FROM city LIMIT 5;

-- Exo 9 : structure d'une table
DESCRIBE city;
USE db_persons;
DESCRIBE person;

-- Exo 10 : insertion, lecture, suppression, modification (slides 40-46)
INSERT INTO person
       VALUES(1, "JOHN", "DOE", 15);

INSERT INTO person
       VALUES(2, "BOB", "CARLTON", 9);

SELECT * FROM person;

SELECT NOM, PRENOM FROM person;

DELETE FROM person WHERE id = 2;

UPDATE person SET points=18 WHERE id=1;
