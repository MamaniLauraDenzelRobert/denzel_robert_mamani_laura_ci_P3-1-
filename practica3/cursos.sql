-- Base de datos: Gestión de Cursos Académicos
-- Autor: Denzel Robert Mamani Laura

CREATE TABLE IF NOT EXISTS cursos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_curso TEXT NOT NULL,
    instructor TEXT NOT NULL,
    creditos INTEGER NOT NULL,
    cupo_maximo INTEGER NOT NULL
);

INSERT INTO cursos (nombre_curso, instructor, creditos, cupo_maximo) VALUES
    ('Programacion Web I', 'Dr. Carlos Lopez', 4, 30),
    ('Base de Datos Avanzada', 'Mg. Ana Flores', 3, 25),
    ('Desarrollo Mobile', 'Ing. Pedro Quispe', 4, 20),
    ('Inteligencia Artificial', 'Dr. Maria Condori', 5, 15),
    ('Redes y Comunicaciones', 'Ing. Juan Mamani', 3, 35);
