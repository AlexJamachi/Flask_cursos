CREATE DATABASE IF NOT EXISTS bd_academica;
USE bd_academica;

CREATE TABLE IF NOT EXISTS cursos (
    id INT(11) AUTO_INCREMENT PRIMARY KEY,
    nombre_curso VARCHAR(255) NOT NULL,
    instructor VARCHAR(255) NOT NULL,
    creditos INT(11) NOT NULL,
    cupo_maximo INT(11) NOT NULL
);

-- Insert sample data
INSERT INTO cursos (nombre_curso, instructor, creditos, cupo_maximo) VALUES
('Matemáticas Avanzadas', 'Dr. Juan Pérez', 4, 30),
('Programación en Python', 'Ing. María López', 5, 25),
('Bases de Datos', 'Lic. Carlos Sánchez', 4, 40);
