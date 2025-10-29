# 🔧 DESAFIO D2: MICROSERVICES CHAOS

## 📋 Instruções
Orquestrar comunicação entre 3 microserviços com falhas intermitentes.

## 🚀 Como executar

### Com Docker Compose:
```bash
# Construir e executar todos os serviços
docker-compose up --build

# Verificar logs
docker-compose logs -f

# Parar serviços
docker-compose down
```

### Execução individual (para desenvolvimento):
```bash
# User Service (porta 3001)
cd user-service && npm install && npm start

# Product Service (porta 3002) 
cd product-service && npm install && npm start

# Order Service (porta 3003)
cd order-service && npm install && npm start
```

## 🚨 Problemas do sistema

1. **Sem health checks** - Serviços podem estar "up" mas não funcionando
2. **User Service instável** - Falha em 30% das requisições
3. **Product Service lento** - Timeouts de 5-25 segundos
4. **Sem retry logic** - Uma falha = falha total
5. **Dependency hell** - Order Service depende dos outros sem fallback
6. **Timeouts não configurados** - Requisições podem travar por muito tempo
7. **Logs inadequados** - Difícil debuggar problemas
8. **Sem circuit breaker** - Cascata de falhas

## 📁 Arquivos
- `docker-compose.yml` - Orquestração dos serviços
- `user-service/` - Serviço de usuários (instável)
- `product-service/` - Serviço de produtos (lento)
- `order-service/` - Serviço de pedidos (dependente)
- `nginx.conf` - Load balancer (criar)
- `docker-compose-resilient.yml` - Sua versão resiliente (criar)

## ✅ Checklist
- [ ] Health checks implementados
- [ ] Circuit breaker ou retry mechanism
- [ ] Timeouts apropriados configurados
- [ ] Logs estruturados para debugging
- [ ] Sistema funcionando com resiliência
- [ ] **Bônus:** Monitoramento distribuído

## 🏆 Pontuação
- Health checks funcionando (60 pts)
- Resiliência implementada (80 pts)
- Timeouts configurados (50 pts)
- Logs melhorados (40 pts)
- Sistema estável (50 pts)
- **Bônus:** Monitoramento distribuído (+60 pts)

## 🧪 Como testar

### Teste básico:
```bash
# Criar pedido
curl -X POST http://localhost:3003/orders \
  -H "Content-Type: application/json" \
  -d '{"userId": 1, "productId": 1, "quantidade": 2}'

# Listar pedidos
curl http://localhost:3003/orders

# Verificar health dos serviços
curl http://localhost:3001/health
curl http://localhost:3002/health
curl http://localhost:3003/health
```

### Teste de resiliência:
```bash
# Parar um serviço e ver o comportamento
docker-compose stop user-service

# Tentar criar pedido (deve falhar graciosamente)
curl -X POST http://localhost:3003/orders \
  -H "Content-Type: application/json" \
  -d '{"userId": 1, "productId": 1}'
```
