# 🎲 DESAFIO D1: CHALLENGE SURPRISE - API

## 📋 Instruções
Criar uma API simples que receba dados via POST, valide formato e retorne confirmação.

## 🚀 Como executar

### Python (Flask):
```bash
pip install flask
python app.py
```

### Node.js (Express):
```bash
npm install express
node server.js
```

### Testar a API:
```bash
curl -X POST http://localhost:3000/api/dados \
  -H "Content-Type: application/json" \
  -d '{"nome":"João","email":"joao@test.com","idade":25,"interesses":["tech","music"]}'
```

## 📋 Especificação

### Endpoint: `POST /api/dados`

**Payload esperado:**
```json
{
    "nome": "string obrigatório",
    "email": "email válido obrigatório", 
    "idade": "número entre 18-100",
    "interesses": ["array de strings"]
}
```

**Resposta sucesso:**
```json
{
    "status": "sucesso",
    "id": "uuid_gerado",
    "timestamp": "ISO_datetime"
}
```

**Resposta erro:**
```json
{
    "status": "erro",
    "mensagem": "descrição do erro"
}
```

## 📁 Arquivos
- `app.py` - Implementação Python/Flask (criar)
- `server.js` - Implementação Node.js/Express (criar)
- `package.json` - Dependências Node.js (criar)
- `requirements.txt` - Dependências Python (criar)
- `test_api.py` - Testes automatizados (criar)

## ✅ Checklist
- [ ] API funcional respondendo em `/api/dados`
- [ ] Validação de nome obrigatório
- [ ] Validação de email válido
- [ ] Validação de idade (18-100)
- [ ] Validação de interesses como array
- [ ] Geração de UUID único
- [ ] Timestamp ISO format
- [ ] Tratamento de erros
- [ ] **Bônus:** Testes automatizados

## 🏆 Pontuação
- API funcional (60 pts)
- Validações implementadas (40 pts)
- Tratamento de erro (25 pts)
- **Bônus:** Testes automatizados (+15 pts)
