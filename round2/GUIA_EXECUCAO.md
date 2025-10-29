# 🔥 GUIA DE EXECUÇÃO - ROUND 2

Este guia contém instruções rápidas para executar todos os desafios do Round 2.

## 📋 Pré-requisitos

### Para todos os desafios:
- Python 3.8+
- Node.js 16+
- PHP 7.4+
- Docker & Docker Compose
- MySQL/SQLite

### Instalação rápida:
```bash
# Python (se não tiver)
brew install python

# Node.js (se não tiver)  
brew install node

# PHP (se não tiver)
brew install php

# Docker (se não tiver)
brew install --cask docker
```

## 🦕 DESAFIO A2: LEGACY MONSTER ATTACK

### Execução:
```bash
cd desafio-a2-legacy-monster

# Setup do banco (opcional)
mysql -u root < database_setup.sql

# Sistema vulnerável
php -S localhost:8000 sistema_vulneravel.php

# Sua solução (após implementar)
php -S localhost:8000 solucao_moderna.php
```

### Arquivos para criar:
- `solucao_moderna.php` - Sistema modernizado
- `config.php` - Configurações seguras

---

## ⚡ DESAFIO B2: PERFORMANCE APOCALYPSE

### Execução:
```bash
cd desafio-b2-performance-apocalypse

# Instalar dependências
npm install

# API lenta (50+ segundos)
npm start

# Sua solução (após otimizar)
npm run solution

# Teste de performance
npm test
```

### Arquivos para criar:
- `api_otimizada.js` - Versão otimizada
- `test_performance.js` - Medições de performance

---

## 🛡️ DESAFIO C2: SECURITY BREACH

### Execução:
```bash
cd desafio-c2-security-breach

# Instalar dependências
pip install -r requirements.txt

# App vulnerável
python app_vulneravel.py

# Sua solução (após corrigir)
python app_segura.py
```

### Arquivos para criar:
- `app_segura.py` - Versão segura
- `security_test.py` - Testes de segurança

---

## 🔧 DESAFIO D2: MICROSERVICES CHAOS

### Execução:
```bash
cd desafio-d2-microservices-chaos

# Com Docker (recomendado)
docker-compose up --build

# Sem Docker (individual)
cd user-service && npm install && npm start &
cd product-service && npm install && npm start &
cd order-service && npm install && npm start &
```

### Arquivos para criar:
- `docker-compose-resilient.yml` - Versão resiliente
- `nginx.conf` - Load balancer
- Implementar health checks nos serviços

---

## 📊 CHECKLIST FINAL

### Antes de submeter:
- [ ] Código executa sem erros
- [ ] Problemas específicos resolvidos
- [ ] Performance/segurança melhorada
- [ ] Testes demonstram melhorias

### Estrutura esperada por desafio:
```
desafio-XX/
├── README.md (instruções)
├── arquivos_originais (código base problemático)
├── sua_solucao (código corrigido)
└── evidencias (testes, logs, etc.)
```

## 🆘 SOLUÇÃO DE PROBLEMAS

### PHP não encontrado:
```bash
brew install php
# ou usar XAMPP/MAMP
```

### Docker não conecta:
```bash
# Verificar se Docker está rodando
docker --version
docker-compose --version
```

### Ports ocupadas:
```bash
# Verificar ports em uso
lsof -i :3000
lsof -i :8000

# Matar processo se necessário
kill -9 <PID>
```

### Dependências Node.js:
```bash
# Limpar cache se necessário
npm cache clean --force
rm -rf node_modules
npm install
```

## 🏆 DICAS DE PONTUAÇÃO

### Por tipo de desafio:
- **Legacy:** Foco na modernização e segurança
- **Performance:** Medir e demonstrar melhorias
- **Security:** Identificar e corrigir todas as vulnerabilidades
- **Microservices:** Resiliência e observabilidade

### Critérios gerais:
- **Funcionalidade:** Sistema deve funcionar corretamente
- **Qualidade:** Código limpo e boas práticas
- **Evidências:** Demonstrar melhorias com testes/métricas
- **Bônus:** Implementações extras além do mínimo

Boa sorte! 🔥
