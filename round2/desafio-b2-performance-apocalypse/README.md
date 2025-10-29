# ⚡ DESAFIO B2: PERFORMANCE APOCALYPSE

## 📋 Instruções
Otimizar API Node.js com performance terrível (50+ segundos → <5 segundos).

## 🚀 Como executar

### Instalar dependências:
```bash
npm install
```

### API original (lenta):
```bash
npm start
# Teste: curl http://localhost:3000/usuarios/1/recomendacoes
```

### Sua solução (otimizada):
```bash
npm run solution
```

### Teste de performance:
```bash
npm test
```

## 🐌 Problemas identificados

1. **Algoritmo O(n³)** - Triple nested loop desnecessário
2. **N+1 Problem** - Query para cada iteração
3. **Sem cache** - Cálculos repetidos
4. **Delays simulados** - Operações síncronas lentas
5. **Sem otimizações** - Dados carregados desnecessariamente

## 📁 Arquivos
- `api_lenta.js` - API original com performance terrível
- `api_otimizada.js` - Sua versão otimizada (criar)
- `test_performance.js` - Script para medir melhorias (criar)
- `package.json` - Dependências do projeto

## ✅ Checklist
- [ ] Algoritmo otimizado (evitar loops desnecessários)
- [ ] Cache implementado
- [ ] Queries melhoradas
- [ ] Tempo < 5 segundos
- [ ] **Bônus:** Monitoramento básico

## 🏆 Pontuação
- Algoritmo otimizado (75 pts)
- Queries melhoradas (50 pts)
- Cache implementado (75 pts)
- Tempo < 5 segundos (50 pts)
- **Bônus:** Monitoramento (+50 pts)

## 🎯 Meta de Performance
- **Antes:** 50+ segundos
- **Depois:** < 5 segundos
- **Melhoria esperada:** 90%+ de redução no tempo
