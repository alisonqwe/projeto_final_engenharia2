CREATE DATABASE plataforma_servicos
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER 'plataforma_app'@'localhost'
IDENTIFIED BY '123456';

GRANT ALL PRIVILEGES ON plataforma_servicos.*
TO 'plataforma_app'@'localhost';

FLUSH PRIVILEGES;