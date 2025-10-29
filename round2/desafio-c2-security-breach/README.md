# 🛡️ DESAFIO C2: SECURITY BREACH

## 📋 Instruções
Corrigir múltiplas vulnerabilidades de segurança em aplicação crítica.

## 🚀 Como executar

### Instalar dependências:
```bash
pip install flask
```

### Aplicação vulnerável:
```bash
python app_vulneravel.py
# Acesse: http://localhost:5000
```

### Sua solução (segura):
```bash
python app_segura.py
```

## 🚨 Vulnerabilidades identificadas

1. **Secret key fraco** - "123456" hardcoded
2. **SQL Injection** - Queries diretas sem prepared statements
3. **XSS** - Output não sanitizado nos templates
4. **Upload sem validação** - Aceita qualquer tipo de arquivo
5. **Sem autorização** - Endpoints admin sem verificação
6. **Command injection** - os.system() com input não validado
7. **XSS via query parameters** - Parâmetros não sanitizados
8. **Debug em produção** - Exposição de informações sensíveis

## 📁 Arquivos
- `app_vulneravel.py` - Aplicação original com vulnerabilidades
- `app_segura.py` - Sua versão segura (criar)
- `requirements.txt` - Dependências do projeto
- `security_test.py` - Testes de segurança (criar)

## ✅ Checklist
- [ ] Secret key segura (random)
- [ ] Prepared statements (SQLite)
- [ ] Sanitização de outputs (XSS prevention)
- [ ] Validação de uploads (whitelist)
- [ ] Sistema de autorização
- [ ] Sanitização de inputs (command injection)
- [ ] Configuração segura (sem debug)
- [ ] **Bônus:** Logs de segurança

## 🏆 Pontuação
- Vulnerabilidades identificadas (80 pts)
- Correções implementadas (120 pts)
- Segurança adicional (40 pts)
- Funcionalidade preservada (30 pts)
- **Bônus:** Logs de segurança (+50 pts)

## 🧪 Como testar as vulnerabilidades

### SQL Injection:
```bash
# Username: admin' OR '1'='1
# Password: qualquer coisa
```

### XSS:
```bash
# Username: <script>alert('XSS')</script>
# Search: ?q=<script>alert('XSS')</script>
```

### Upload malicioso:
```bash
# Tente fazer upload de arquivo .php ou .sh
```

### Command injection:
```bash
# Acesse: /admin/delete_all
```
