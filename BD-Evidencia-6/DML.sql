DROP TABLE IF EXISTS Usuarios_Dispositivos;
DROP TABLE IF EXISTS RegistroActividad;
DROP TABLE IF EXISTS Automatizaciones;
DROP TABLE IF EXISTS Dispositivos;
DROP TABLE IF EXISTS Usuarios;

CREATE TABLE Usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    rol ENUM('admin', 'estandar') DEFAULT 'estandar'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE Dispositivos (
    id_dispositivo INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    marca VARCHAR(50),
    estado VARCHAR(50) DEFAULT 'apagado'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE Automatizaciones (
    id_auto INT AUTO_INCREMENT PRIMARY KEY,
    descripcion VARCHAR(150) NOT NULL,
    hora_programada TIME NOT NULL,
    id_dispositivo INT,
    FOREIGN KEY (id_dispositivo) REFERENCES Dispositivos(id_dispositivo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE RegistroActividad (
    id_registro INT AUTO_INCREMENT PRIMARY KEY,
    id_dispositivo INT,
    accion VARCHAR(50),
    fecha_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_dispositivo) REFERENCES Dispositivos(id_dispositivo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE Usuarios_Dispositivos (
    id_usuario INT,
    id_dispositivo INT,
    PRIMARY KEY (id_usuario, id_dispositivo),
    FOREIGN KEY (id_usuario) REFERENCES Usuarios(id_usuario),
    FOREIGN KEY (id_dispositivo) REFERENCES Dispositivos(id_dispositivo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO Usuarios (nombre, correo, rol) VALUES
('Lucas González', 'lucas@smarthome.com', 'admin'),
('Nazarena Gaston', 'nazarena@smarthome.com', 'estandar'),
('Ismael Iriarte', 'ismael@smarthome.com', 'estandar'),
('Julia Torres', 'julia@smarthome.com', 'estandar'),
('Mariano Díaz', 'mariano@smarthome.com', 'estandar'),
('Sofía Rivas', 'sofia@smarthome.com', 'estandar'),
('Gonzalo Gómez', 'gonzalo@smarthome.com', 'estandar'),
('Paula Vera', 'paula@smarthome.com', 'estandar'),
('Esteban Soto', 'esteban@smarthome.com', 'estandar'),
('Nadia Ruiz', 'nadia@smarthome.com', 'estandar');

INSERT INTO Dispositivos (nombre, tipo, marca, estado) VALUES
('Luz Living', 'Luz', 'Living', 'encendido'),
('Luz Cocina', 'Luz', 'Cocina', 'apagado'),
('Luz Dormitorio', 'Luz', 'Dormitorio', 'encendido'),
('Aire Acondicionado', 'Climatización', 'Dormitorio', 'apagado'),
('Televisor', 'Entretenimiento', 'Living', 'encendido'),
('Puerta Principal', 'Acceso', 'Entrada', 'apagado'),
('Cámara Entrada', 'Seguridad', 'Entrada', 'encendido'),
('Cámara Patio', 'Seguridad', 'Patio', 'apagado'),
('Cortina', 'Domótica', 'Living', 'apagado'),
('Parlante', 'Audio', 'Cocina', 'encendido');

INSERT INTO Automatizaciones (descripcion, hora_programada, id_dispositivo) VALUES
('Encender luz del living al atardecer', '19:30:00', 1),
('Apagar aire a medianoche', '00:00:00', 4),
('Encender cámara de entrada 22:00', '22:00:00', 7),
('Subir cortina 07:00', '07:00:00', 9),
('Encender parlante 08:00', '08:00:00', 10),
('Encender luz cocina 06:30', '06:30:00', 2),
('Apagar luz dormitorio 23:00', '23:00:00', 3),
('Encender televisor 20:00', '20:00:00', 5),
('Cerrar puerta 23:30', '23:30:00', 6),
('Encender cámara patio 21:00', '21:00:00', 8);

INSERT INTO RegistroActividad (id_dispositivo, accion) VALUES
(1, 'Encendido'),
(2, 'Apagado'),
(3, 'Encendido'),
(4, 'Apagado'),
(5, 'Encendido'),
(6, 'Bloqueada'),
(7, 'Grabando'),
(8, 'Inactiva'),
(9, 'Abierta'),
(10, 'Encendido');

INSERT INTO Usuarios_Dispositivos (id_usuario, id_dispositivo) VALUES
(1,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,10);

SELECT * FROM Usuarios;
SELECT * FROM Dispositivos;
SELECT * FROM Automatizaciones;
SELECT * FROM RegistroActividad;
SELECT * FROM Usuarios_Dispositivos;

SELECT u.nombre AS Usuario, d.nombre AS Dispositivo, d.marca
FROM Usuarios u
JOIN Usuarios_Dispositivos ud ON u.id_usuario = ud.id_usuario
JOIN Dispositivos d ON ud.id_dispositivo = d.id_dispositivo
ORDER BY u.nombre;

SELECT a.descripcion AS Automatizacion, a.hora_programada, d.nombre AS Dispositivo
FROM Automatizaciones a
JOIN Dispositivos d ON a.id_dispositivo = d.id_dispositivo
ORDER BY a.hora_programada;

SELECT r.id_registro, d.nombre AS Dispositivo, d.tipo, r.accion, r.fecha_hora
FROM RegistroActividad r
JOIN Dispositivos d ON r.id_dispositivo = d.id_dispositivo
ORDER BY r.fecha_hora DESC;

SELECT u.nombre AS Usuario, d.nombre AS Dispositivo, d.tipo
FROM Usuarios u
JOIN Usuarios_Dispositivos ud ON u.id_usuario = ud.id_usuario
JOIN Dispositivos d ON ud.id_dispositivo = d.id_dispositivo
WHERE d.tipo = 'Seguridad';

SELECT nombre
FROM Dispositivos
WHERE id_dispositivo IN (
    SELECT id_dispositivo FROM Automatizaciones WHERE hora_programada < '20:00:00'
);

SELECT nombre
FROM Usuarios
WHERE id_usuario IN (
    SELECT id_usuario
    FROM Usuarios_Dispositivos ud
    JOIN Dispositivos d ON ud.id_dispositivo = d.id_dispositivo
    WHERE d.estado = 'encendido'
);
