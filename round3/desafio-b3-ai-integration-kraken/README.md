# 🦑 DESAFIO B3: AI INTEGRATION KRAKEN

## 🎭 CENÁRIO ÉPICO
> *"O Kraken da Integração emergiu das profundezas do oceano tecnológico! Três APIs de IA diferentes precisam trabalhar em harmonia, mas estão em guerra. Rate limits estourando, tokens corrompidos, responses malformados. Apenas um arquiteto de IA supremo pode unificar as forças e trazer paz ao reino digital!"*

## 📋 Instruções
Criar um orquestrador universal que gerencie múltiplas APIs de IA com resiliência total.

## 🚀 Como executar

### Sistema caótico:
```bash
npm install
npm start

# Testar problema
curl -X POST http://localhost:3000/api/ai/process \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello, AI!"}'

# Teste de carga (vai falhar)
curl -X POST http://localhost:3000/api/ai/load-test \
  -H "Content-Type: application/json" \
  -d '{"requests": 50}'
```

### Sua solução:
```bash
npm run solution
```

## 🐙 Problemas do Kraken

### Core Issues:
1. **Sem load balancing** - Sempre tenta OpenAI primeiro
2. **Sem fallback** - Falha de uma API = falha total
3. **Sem rate limiting** - APIs sobrecarregadas
4. **Sem retry logic** - Uma falha = game over
5. **Sem cache** - Requisições duplicadas custam dinheiro
6. **Falha = fim do mundo** - Sem graceful degradation

### Cenários Críticos:
- 500 requests simultâneos chegando
- OpenAI fora do ar por 5 minutos
- Rate limits atingidos constantemente
- Custos explodindo sem controle

## 📁 Arquivos
- `ai-orchestrator-broken.js` - Orquestrador caótico
- `server.js` - API server
- `package.json` - Dependências

### Arquivos para criar:
- `ai-orchestrator-fixed.js` - Versão resiliente
- `load-balancer.js` - Sistema de balanceamento
- `cache-manager.js` - Sistema de cache
- `rate-limiter.js` - Controle de rate limiting
- `monitoring.js` - Monitoramento e alertas

## ✅ Checklist
- [ ] Load balancing entre as 3 APIs implementado
- [ ] Sistema de fallback automático
- [ ] Rate limiting inteligente
- [ ] Cache para respostas frequentes
- [ ] Retry logic com backoff exponencial
- [ ] Monitoramento de custos e usage
- [ ] **Bônus:** Alertas e recuperação automática

## 🏆 Pontuação
- Load balancing funcionando (100 pts)
- Fallback system implementado (100 pts)
- Rate limiting controlado (80 pts)
- Cache implementado (70 pts)
- Retry logic funcional (80 pts)
- **Bônus Kraken:** Monitoramento e alertas (+150 pts)

## 🧪 Como testar

### Teste básico:
```bash
# Requisição simples
curl -X POST http://localhost:3000/api/ai/process \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Explique machine learning"}'

# Verificar stats
curl http://localhost:3000/api/ai/stats
```

### Teste de resiliência:
```bash
# Teste de carga pesada
curl -X POST http://localhost:3000/api/ai/load-test \
  -H "Content-Type: application/json" \
  -d '{"requests": 100}'

# Teste com cache
curl -X POST http://localhost:3000/api/ai/process \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Same prompt", "useCache": true}'
```

### Cenários épicos:
1. **Tsunami de requests** - 500+ simultâneos
2. **API apocalypse** - OpenAI down por 5 min
3. **Rate limit hell** - Todos os limites atingidos
4. **Cost explosion** - $1000+ em tokens
