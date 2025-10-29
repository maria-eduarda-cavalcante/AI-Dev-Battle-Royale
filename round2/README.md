# 🔥 ROUND 2 - STACK WARS

Problemas críticos de sistemas legados e performance. Tempo total: 25 minutos.

## 🚀 SETUP RÁPIDO

Para configurar todos os desafios automaticamente:

```bash
# Navegar para o Round 2
cd challenges/round2

# Ler guia detalhado
cat GUIA_EXECUCAO.md

# Setup manual por desafio
cd desafio-XX && npm install  # ou pip install -r requirements.txt
```

### 📁 Estrutura dos Desafios
- `desafio-a2-legacy-monster/` - Modernizar PHP vulnerável
- `desafio-b2-performance-apocalypse/` - Otimizar API Node.js lenta
- `desafio-c2-security-breach/` - Corrigir vulnerabilidades Python
- `desafio-d2-microservices-chaos/` - Orquestrar microserviços instáveis

---

## 🦕 DESAFIO A2: LEGACY MONSTER ATTACK
**Tempo:** 12 minutos | **Pontos:** 250 total

### 🎯 MISSÃO
Modernizar sistema de login PHP vulnerável para padrões atuais de segurança

### 📦 CÓDIGO LEGACY FORNECIDO
```php
<?php
// Sistema de login PHP 5.6
session_start();

if ($_POST['acao'] == 'login') {
    $email = $_POST['email'];
    $senha = $_POST['senha'];
    
    $sql = "SELECT * FROM usuarios WHERE email = '$email'";
    $result = mysqli_query($conexao, $sql);
    $usuario = mysqli_fetch_assoc($result);
    
    if ($usuario && md5($senha) == $usuario['senha']) {
        $_SESSION['usuario_id'] = $usuario['id'];
        echo "<h1>Bem-vindo " . $_POST['nome'] . "</h1>";
    } else {
        echo "Login inválido";
    }
}
?>

<form method="POST">
    <input type="hidden" name="acao" value="login">
    <input type="email" name="email" required>
    <input type="password" name="senha" required>
    <input type="text" name="nome" placeholder="Nome para exibição">
    <button type="submit">Login</button>
</form>
```

### ✅ ENTREGÁVEIS
- Sistema migrado para PHP moderno (7.4+)
- Proteção contra SQL injection (prepared statements)
- Hash seguro de senhas (password_hash/password_verify)
- Sanitização de outputs (XSS prevention)
- Estrutura básica organizada

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Migração para PHP moderno (50 pts)
- Segurança implementada (100 pts)
- Código estruturado (50 pts)
- Funcionalidade preservada (50 pts)
- **Bônus:** CSRF protection implementado (+50 pts)

---

## ⚡ DESAFIO B2: PERFORMANCE APOCALYPSE
**Tempo:** 12 minutos | **Pontos:** 250 total

### 🎯 MISSÃO
Otimizar API Node.js com performance terrível (50+ segundos → <5 segundos)

### 📦 CÓDIGO LENTO FORNECIDO
```javascript
const express = require('express');
const app = express();

// API com performance TERRÍVEL - 50+ segundos de resposta
app.get('/usuarios/:id/recomendacoes', async (req, res) => {
    const userId = req.params.id;
    
    const usuarios = await getUsuarios(); // 1000+ usuários
    const produtos = await getProdutos(); // 1000+ produtos
    const avaliacoes = await getAvaliacoes(); // 10000+ avaliações
    
    let recomendacoes = [];
    
    // Triple nested loop - ALGORITMO ASSASSINO!
    for(let i = 0; i < usuarios.length; i++) {
        for(let j = 0; j < produtos.length; j++) {
            for(let k = 0; k < avaliacoes.length; k++) {
                // Query para cada iteração - N+1 PROBLEM!
                const similaridade = await calcularSimilaridade(
                    userId, usuarios[i].id, produtos[j].id
                );
                
                if(similaridade > 0.8) {
                    recomendacoes.push({
                        produto: produtos[j],
                        score: similaridade
                    });
                }
            }
        }
    }
    
    res.json(recomendacoes);
});

async function calcularSimilaridade(user1, user2, produtoId) {
    // Simula cálculo pesado sem cache
    await new Promise(resolve => setTimeout(resolve, 100));
    return Math.random();
}

// Mock functions para teste
async function getUsuarios() {
    return Array.from({length: 100}, (_, i) => ({id: i+1, nome: `User${i+1}`}));
}

async function getProdutos() {
    return Array.from({length: 100}, (_, i) => ({id: i+1, nome: `Produto${i+1}`}));
}

async function getAvaliacoes() {
    return Array.from({length: 1000}, (_, i) => ({userId: i%100+1, produtoId: i%100+1, nota: 5}));
}
```

### ✅ ENTREGÁVEIS
- Tempo de resposta < 5 segundos
- Algoritmo otimizado (evitar nested loops desnecessários)
- Cache básico implementado
- Evidência de melhoria (antes/depois)

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Algoritmo otimizado (75 pts)
- Queries melhoradas (50 pts)
- Cache implementado (75 pts)
- Tempo < 5 segundos (50 pts)
- **Bônus:** Monitoramento básico adicionado (+50 pts)

---

## 🛡️ DESAFIO C2: SECURITY BREACH
**Tempo:** 12 minutos | **Pontos:** 270 total

### 🎯 MISSÃO
Corrigir múltiplas vulnerabilidades de segurança em aplicação crítica

### 📦 APLICAÇÃO VULNERÁVEL
```python
from flask import Flask, request, render_template_string, redirect
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "123456"

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    conn = sqlite3.connect('database.db')
    user = conn.execute(query).fetchone()
    
    if user:
        return render_template_string(f"<h1>Bem-vindo {username}!</h1>")
    else:
        return "Login inválido"

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    file.save(f"uploads/{file.filename}")
    return "Upload realizado"

@app.route('/admin/<action>')
def admin(action):
    if action == "delete_all":
        os.system("rm -rf data/*")
    return f"Ação {action} executada"

@app.route('/search')
def search():
    term = request.args.get('q')
    return f"Resultados para: {term}"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
```

### ✅ ENTREGÁVEIS
- Todas as vulnerabilidades identificadas e corrigidas
- Implementação de autenticação/autorização básica
- Validação adequada de inputs
- Configuração segura da aplicação

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Vulnerabilidades identificadas (80 pts)
- Correções implementadas (120 pts)
- Segurança adicional (40 pts)
- Funcionalidade preservada (30 pts)
- **Bônus:** Logs de segurança adicionados (+50 pts)

---

## 🔧 DESAFIO D2: MICROSERVICES CHAOS
**Tempo:** 12 minutos | **Pontos:** 280 total

### 🎯 MISSÃO
Orquestrar comunicação entre 3 microserviços com falhas intermitentes

### 📦 CENÁRIO DO CAOS
```yaml
# docker-compose.yml - Sistema instável
version: '3.8'
services:
  user-service:
    image: user-api:latest
    ports:
      - "3001:3000"

  product-service:
    image: product-api:latest
    ports:
      - "3002:3000"

  order-service:
    image: order-api:latest
    ports:
      - "3003:3000"
    depends_on:
      - user-service
      - product-service
```

### 📦 CÓDIGO DO PROBLEMA
```javascript
// order-service/index.js - Falha em cascata
const express = require('express');
const axios = require('axios');
const app = express();

app.post('/orders', async (req, res) => {
    try {
        const user = await axios.get(`http://user-service:3000/users/${req.body.userId}`);
        const product = await axios.get(`http://product-service:3000/products/${req.body.productId}`);
        
        const order = {
            id: Date.now(),
            user: user.data,
            product: product.data,
            total: product.data.price * req.body.quantity
        };
        
        res.json(order);
    } catch (error) {
        console.log('Erro');
        res.status(500).json({error: 'Falha'});
    }
});
```

### ✅ ENTREGÁVEIS
- Health checks implementados
- Circuit breaker ou retry mechanism
- Timeouts apropriados configurados
- Logs estruturados para debugging
- Sistema funcionando com resiliência

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Health checks funcionando (60 pts)
- Resiliência implementada (80 pts)
- Timeouts configurados (50 pts)
- Logs melhorados (40 pts)
- Sistema estável (50 pts)
- **Bônus:** Monitoramento distribuído (+60 pts)

---

## 🎯 VARIAÇÕES POR EQUIPE

### Equipes E2-J2
Cada equipe receberá uma variação específica:

- **E2:** Legacy Monster (sistema Java Spring Boot antigo)
- **F2:** Performance Apocalypse (algoritmo Python pandas lento)
- **G2:** Security Breach (aplicação Ruby on Rails)
- **H2:** Microservices Chaos (arquitetura .NET Core)
- **I2:** Legacy Monster (sistema Django 1.x)
- **J2:** Performance Apocalypse (consultas SQL N+1)

### 📝 NOTAS IMPORTANTES
- Todos os desafios mantêm complexidade equivalente
- Tempo e pontuação idênticos entre variações
- Material específico fornecido por equipe
- Foco em problemas reais de produção
