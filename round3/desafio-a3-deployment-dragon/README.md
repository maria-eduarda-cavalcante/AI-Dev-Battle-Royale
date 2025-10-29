# 🐉 DESAFIO A3: THE DEPLOYMENT DRAGON

## 🎭 CENÁRIO ÉPICO
> *"BREAKING: Deploy automatizado falhou em produção! CEO ligando a cada minuto! O Dragon do Deploy despertou com toda sua fúria. Dockerfile corrompido, conexões falhando, pipeline quebrado. Apenas um verdadeiro mestre DevOps pode domá-lo antes que a empresa entre em colapso total!"*

## 📋 Instruções
Corrigir deploy quebrado na sexta-feira às 17:45 e salvar a empresa!

## 🚀 Como executar

### Sistema quebrado:
```bash
# Tentar build (vai falhar)
docker build -f Dockerfile.broken -t broken-app .

# Tentar subir (vai falhar)  
docker-compose -f docker-compose.broken.yml up
```

### Sua solução:
```bash
# Dockerfile corrigido
docker build -t fixed-app .

# Docker-compose funcionando
docker-compose up -d

# Pipeline CI/CD funcionando
# (simular com script local)
```

## 🐛 Problemas identificados

### Dockerfile:
1. **Copy ineficiente** - COPY . . antes de npm install
2. **Sem variáveis de ambiente**
3. **Porta hardcoded**
4. **Sem healthcheck**
5. **Comando não otimizado**

### Pipeline CI/CD:
6. **Sem build steps**
7. **Sem testes**
8. **Deploy direto sem validação**

### Docker Compose:
9. **Sem networks**
10. **Sem volumes persistentes**
11. **Sem restart policy**
12. **Sem environment variables no banco**
13. **Sem persistent volume para PostgreSQL**

## 📁 Arquivos
- `Dockerfile.broken` - Dockerfile problemático
- `docker-compose.broken.yml` - Compose quebrado
- `github-workflow-broken.yml` - Pipeline falhando
- `src/app.js` - Aplicação Node.js
- `package.json` - Dependências

### Arquivos para criar:
- `Dockerfile` - Versão corrigida e otimizada
- `docker-compose.yml` - Compose funcional
- `.github/workflows/deploy.yml` - Pipeline CI/CD
- `docker-healthcheck.js` - Script de healthcheck
- `.dockerignore` - Arquivos a ignorar

## ✅ Checklist
- [ ] Dockerfile otimizado (multi-stage, cache layers)
- [ ] Variáveis de ambiente configuradas
- [ ] Healthcheck implementado
- [ ] Docker-compose com networks e volumes
- [ ] Pipeline CI/CD básico funcional
- [ ] Aplicação rodando e acessível
- [ ] **Bônus:** Deploy automatizado completo

## 🏆 Pontuação
- Aplicação rodando (100 pts)
- Dockerfile corrigido (100 pts)
- Pipeline básico funcional (100 pts)
- Docker-compose funcionando (100 pts)
- **Bônus Épico:** Deploy automatizado completo (+150 pts)

## 🧪 Como testar

### Teste local:
```bash
# Build e run
docker-compose up -d

# Testar endpoints
curl http://localhost:3000/health
curl http://localhost:3000/api/users

# Verificar logs
docker-compose logs -f
```

### Teste de produção:
```bash
# Simular pipeline
./simulate-pipeline.sh

# Verificar deploy
curl http://localhost:3000/
```
