-- Script para setup do banco de dados de teste
CREATE DATABASE IF NOT EXISTS sistema_login;
USE sistema_login;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    nome VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inserir usuário de teste (senha: 123456)
INSERT INTO usuarios (email, senha, nome) VALUES 
('test@exemplo.com', '5d41402abc4b2a76b9719d911017c592', 'Usuário Teste');

-- Para versão moderna, a senha seria:
-- password_hash('123456', PASSWORD_DEFAULT)
