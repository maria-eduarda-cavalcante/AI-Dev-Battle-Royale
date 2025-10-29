# 🦕 DESAFIO A2: LEGACY MONSTER ATTACK

## 📋 Instruções
Modernizar sistema de login PHP vulnerável para padrões atuais de segurança.

## 🚀 Como executar

### Sistema original (vulnerable):
```bash
# Instalar PHP se necessário
brew install php

# Executar sistema original
php -S localhost:8000 sistema_vulneravel.php
```

### Sua solução (após modernizar):
```bash
php -S localhost:8000 solucao_moderna.php
```

## 🔍 Vulnerabilidades a corrigir

1. **SQL Injection** - Queries diretas sem prepared statements
2. **Hash inseguro** - MD5 sem salt
3. **XSS** - Output não sanitizado
4. **CSRF** - Formulário sem proteção
5. **Estrutura antiga** - PHP 5.6 patterns

## 📁 Arquivos
- `sistema_vulneravel.php` - Sistema original com vulnerabilidades
- `solucao_moderna.php` - Sua versão modernizada (criar)
- `database_setup.sql` - Script para setup do banco (criar)
- `config.php` - Configurações seguras (criar)

## ✅ Checklist
- [ ] Migração para PHP 7.4+
- [ ] Prepared statements implementados
- [ ] password_hash() / password_verify()
- [ ] Sanitização de outputs (htmlspecialchars)
- [ ] Estrutura organizada (classes/funções)
- [ ] **Bônus:** CSRF protection

## 🏆 Pontuação
- Migração para PHP moderno (50 pts)
- Segurança implementada (100 pts)
- Código estruturado (50 pts)
- Funcionalidade preservada (50 pts)
- **Bônus:** CSRF protection (+50 pts)
