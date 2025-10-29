#!/bin/bash

# Script para testar a API automaticamente

echo "🧪 Testando API do Desafio D1..."

# Teste 1: Dados válidos
echo "\n📋 Teste 1: Dados válidos"
curl -X POST http://localhost:5000/api/dados \
  -H "Content-Type: application/json" \
  -d '{"nome":"João Silva","email":"joao@exemplo.com","idade":28,"interesses":["tecnologia","música"]}' \
  -w "\nStatus: %{http_code}\n"

# Teste 2: Email inválido
echo "\n📋 Teste 2: Email inválido"
curl -X POST http://localhost:5000/api/dados \
  -H "Content-Type: application/json" \
  -d '{"nome":"Maria","email":"email-inválido","idade":25,"interesses":["arte"]}' \
  -w "\nStatus: %{http_code}\n"

# Teste 3: Idade fora do range
echo "\n📋 Teste 3: Idade inválida"
curl -X POST http://localhost:5000/api/dados \
  -H "Content-Type: application/json" \
  -d '{"nome":"Pedro","email":"pedro@exemplo.com","idade":17,"interesses":["esportes"]}' \
  -w "\nStatus: %{http_code}\n"

# Teste 4: Nome obrigatório ausente
echo "\n📋 Teste 4: Nome ausente"
curl -X POST http://localhost:5000/api/dados \
  -H "Content-Type: application/json" \
  -d '{"email":"ana@exemplo.com","idade":30,"interesses":["leitura"]}' \
  -w "\nStatus: %{http_code}\n"

# Listar dados salvos
echo "\n📋 Dados salvos:"
curl -X GET http://localhost:5000/api/dados
