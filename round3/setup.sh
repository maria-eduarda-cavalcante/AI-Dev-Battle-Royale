#!/bin/bash

echo "👑 SETUP AUTOMÁTICO - ROUND 3: BOSS BATTLE"
echo "=========================================="

# Verificar pré-requisitos avançados
echo "\n🔍 Verificando pré-requisitos para Boss Battles..."

# Docker & Docker Compose
if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "✅ Docker: $(docker --version | cut -d' ' -f3)"
    echo "✅ Docker Compose: $(docker-compose --version | cut -d' ' -f4)"
else
    echo "❌ Docker/Docker-compose não encontrado. Instale com: brew install --cask docker"
    exit 1
fi

# Python
if command -v python3 &> /dev/null; then
    echo "✅ Python3: $(python3 --version)"
else
    echo "❌ Python3 não encontrado. Instale com: brew install python"
    exit 1
fi

# Node.js
if command -v node &> /dev/null; then
    echo "✅ Node.js: $(node --version)"
else
    echo "❌ Node.js não encontrado. Instale com: brew install node"
    exit 1
fi

echo "\n📦 Configurando Boss Battles..."

# Setup Deployment Dragon
echo "🐉 Configurando Deployment Dragon..."
cd desafio-a3-deployment-dragon
if [ -f "package.json" ]; then
    npm install
    echo "✅ Deployment Dragon - dependências instaladas"
else
    echo "❌ package.json não encontrado no Deployment Dragon"
fi
cd ..

# Setup AI Integration Kraken  
echo "🦑 Configurando AI Integration Kraken..."
cd desafio-b3-ai-integration-kraken
if [ -f "package.json" ]; then
    npm install
    echo "✅ AI Integration Kraken - dependências instaladas"
else
    echo "❌ package.json não encontrado no AI Kraken"
fi
cd ..

# Setup Quantum Database Destroyer
echo "🗄️ Configurando Quantum Database Destroyer..."
cd desafio-c3-quantum-database-destroyer
if [ -f "requirements.txt" ]; then
    pip3 install -r requirements.txt
    echo "✅ Quantum Database - dependências Python instaladas"
else
    echo "❌ requirements.txt não encontrado no Quantum Database"
fi
cd ..

# Setup Time Titan Challenge
echo "⏰ Configurando Time Titan Challenge..."
cd desafio-d3-time-titan-challenge
echo "✅ Time Titan - apenas Python padrão necessário"
cd ..

echo "\n🚀 Testando configurações..."

# Testar Docker
echo "🐳 Testando Docker..."
if docker run --rm hello-world &> /dev/null; then
    echo "✅ Docker funcionando"
else
    echo "⚠️  Docker pode ter problemas - verifique se está rodando"
fi

# Verificar ports disponíveis
echo "🔌 Verificando portas necessárias..."
PORTS=(3000 5432 27017 7474 7687)
for port in "${PORTS[@]}"; do
    if lsof -Pi :$port -sTCP:LISTEN -t &> /dev/null; then
        echo "⚠️  Porta $port ocupada - pode causar conflitos"
    else
        echo "✅ Porta $port disponível"
    fi
done

echo "\n🎉 SETUP DOS BOSS BATTLES CONCLUÍDO!"
echo "===================================="
echo "📖 Leia o GUIA_EXECUCAO.md para estratégias de vitória"
echo ""
echo "👑 BOSS BATTLES DISPONÍVEIS:"
echo "🐉 A3: Deployment Dragon (desafio-a3-deployment-dragon/)"
echo "🦑 B3: AI Integration Kraken (desafio-b3-ai-integration-kraken/)"
echo "🗄️ C3: Quantum Database Destroyer (desafio-c3-quantum-database-destroyer/)"  
echo "⏰ D3: Time Titan Challenge (desafio-d3-time-titan-challenge/)"
echo ""
echo "💀 DIFICULDADE: EXTREMA"
echo "⏱️  TEMPO: 10 minutos por battle"
echo "🏆 PONTUAÇÃO: 400-700 pontos cada"
echo ""
echo "QUE A BATALHA FINAL COMECE! 👑"
