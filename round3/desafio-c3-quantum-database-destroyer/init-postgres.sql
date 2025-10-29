-- Inicialização do PostgreSQL (Dimensão Relacional)
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dados de teste
INSERT INTO users (id, name, email) VALUES 
(1, 'João Silva', 'joao@exemplo.com'),
(2, 'Maria Santos', 'maria@exemplo.com'),
(3, 'Pedro Costa', 'pedro@exemplo.com'),
(4, 'Ana Lima', 'ana@exemplo.com'),
(5, 'Carlos Mendes', 'carlos@exemplo.com')
ON CONFLICT (id) DO NOTHING;

-- Função para atualizar timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger para auto-update do timestamp
DROP TRIGGER IF EXISTS update_users_updated_at ON users;
CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
