CREATE DATABASE IF NOT EXISTS estado_cuenta_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE estado_cuenta_db;

DROP TABLE IF EXISTS estados;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ci VARCHAR(30),
  nombre VARCHAR(150),
  nic VARCHAR(50),
  codigo_usuario VARCHAR(50),
  pin_hash VARCHAR(255) NOT NULL,
  UNIQUE KEY uk_ci (ci),
  UNIQUE KEY uk_nic (nic),
  UNIQUE KEY uk_cod (codigo_usuario)
);

CREATE TABLE estados (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  periodo VARCHAR(10) NOT NULL,
  saldo_actual INT NOT NULL,
  vencimiento VARCHAR(20),
  archivo_pdf VARCHAR(255) NOT NULL,
  CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Inserta usuarios demo (PIN=1234). Actualizá pin_hash si tu hash es distinto.
INSERT INTO users (ci,nombre,nic,codigo_usuario,pin_hash) VALUES
('1234567','Juan Silvagni','NIC001','USR-001','$pbkdf2-sha256$600000$demo$6KBXl5q3X3i8kUp9G1TgCwT6p6pU8pPq2nA7aAmu0Zc'),
('7654321','María López','NIC002','USR-002','$pbkdf2-sha256$600000$demo$6KBXl5q3X3i8kUp9G1TgCwT6p6pU8pPq2nA7aAmu0Zc');

INSERT INTO estados (user_id, periodo, saldo_actual, vencimiento, archivo_pdf) VALUES
(1,'2025-09',250000,'2025-10-15','estado_juan_2025-09.pdf'),
(1,'2025-10',180000,'2025-11-15','estado_juan_2025-10.pdf'),
(2,'2025-09',95000,'2025-10-12','estado_maria_2025-09.pdf');
