#!/bin/bash

echo "🚀 SETUP AUTOMÁTICO - AI DEV BATTLE ROYALE - ROUND 1"
echo "=================================================="

# Verificar pré-requisitos
echo "\n🔍 Verificando pré-requisitos..."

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

# Java (opcional)
if command -v java &> /dev/null; then
    echo "✅ Java: $(java -version 2>&1 | head -n 1)"
else
    echo "⚠️  Java não encontrado (opcional). Instale com: brew install openjdk"
fi

echo "\n📦 Instalando dependências..."

# Setup Desafio D1 - Node.js
echo "🔧 Configurando Desafio D1 (Node.js)..."
cd desafio-d1-challenge-surprise
if [ -f "package.json" ]; then
    npm install
    echo "✅ Dependências Node.js instaladas"
else
    echo "❌ package.json não encontrado"
fi
cd ..

# Setup Desafio D1 - Python
echo "🔧 Configurando Desafio D1 (Python)..."
cd desafio-d1-challenge-surprise
if [ -f "requirements.txt" ]; then
    pip3 install -r requirements.txt
    echo "✅ Dependências Python instaladas"
else
    echo "❌ requirements.txt não encontrado"
fi
cd ..

# Tornar scripts executáveis
echo "\n🔧 Configurando permissões..."
find . -name "*.sh" -exec chmod +x {} \;
echo "✅ Scripts tornados executáveis"

echo "\n🎉 SETUP CONCLUÍDO!"
echo "=============================="
echo "📖 Leia o GUIA_EXECUCAO.md para instruções detalhadas"
echo "🚀 Escolha um desafio e comece a programar!"
echo ""
echo "Desafios disponíveis:"
echo "🔄 A1: Code Translator (desafio-a1-translator/)"
echo "🐛 B1: Bug Detective (desafio-b1-bug-detective/)"
echo "📝 C1: Instant Docs (desafio-c1-instant-docs/)"
echo "🎲 D1: Challenge Surprise (desafio-d1-challenge-surprise/)"
