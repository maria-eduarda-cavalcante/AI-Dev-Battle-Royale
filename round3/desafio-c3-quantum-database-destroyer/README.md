# 🗄️ DESAFIO C3: QUANTUM DATABASE DESTROYER

## 🎭 CENÁRIO ÉPICO
> *"O Destroyer Quântico corrompeu o espaço-tempo dos dados! Três bancos diferentes (SQL, NoSQL, Graph) estão em dimensões paralelas e precisam sincronizar para salvar a realidade. Transações impossíveis, consistência quebrada, dados duplicados em múltiplas realidades. Apenas um mestre dos dados pode restaurar o equilíbrio cósmico!"*

## 📋 Instruções
Sincronizar dados entre 3 tipos de banco sem perder consistência.

## 🚀 Como executar

### Setup completo com Docker:
```bash
# Subir todos os bancos
docker-compose up -d

# Aguardar inicialização (2-3 minutos)
docker-compose logs -f

# Executar sistema fragmentado
python quantum_data_sync.py
```

### Setup manual (desenvolvimento):
```bash
# PostgreSQL
brew install postgresql
brew services start postgresql
createdb quantum_db
psql quantum_db < init-postgres.sql

# MongoDB
brew install mongodb-community
brew services start mongodb-community

# Neo4j
brew install --cask neo4j
# Configurar password: password123
# Executar queries do init-neo4j.cypher

# Instalar dependências Python
pip install psycopg2-binary pymongo neo4j
```

## 🌌 Problemas Quânticos

### Core Issues:
1. **Sem orquestração** - 3 conexões independentes
2. **Sem transação distribuída** - Dados podem ficar inconsistentes
3. **Sem rollback** - Falha parcial = caos total
4. **Sem detecção de conflitos** - Escritas concorrentes se sobrepõem
5. **Sem fallback** - Um banco down = sistema quebrado
6. **Sem consistência** - Realidades paralelas divergentes

### Cenários de Teste:
```json
{
    "user_id": 12345,
    "changes": {
        "email": "novo@email.com",        
        "preferences": {"theme": "dark"},  
        "follows": [67890, 11111]         
    },
    "requirements": {
        "consistency": "strong",
        "fallback": "graceful",
        "rollback": "automatic"
    }
}
```

## 📁 Arquivos
- `quantum_data_sync.py` - Sistema fragmentado
- `docker-compose.yml` - Setup completo dos bancos
- `init-postgres.sql` - Schema PostgreSQL
- `init-mongo.js` - Setup MongoDB
- `init-neo4j.cypher` - Setup Neo4j

### Arquivos para criar:
- `quantum_sync_fixed.py` - Sistema com consistência
- `transaction_coordinator.py` - Coordenador 2PC
- `conflict_resolver.py` - Resolver conflitos
- `fallback_manager.py` - Degradação graceful

## ✅ Checklist
- [ ] Sistema de transação distribuída (2PC)
- [ ] Sincronização entre os 3 bancos
- [ ] Rollback automático em caso de falha
- [ ] Detecção de conflitos de dados
- [ ] Fallback graceful se um banco indisponível
- [ ] **Bônus:** Recuperação automática de partições

## 🏆 Pontuação
- Sincronização funcionando (120 pts)
- Transação distribuída básica (100 pts)
- Rollback implementado (80 pts)
- Detecção de conflitos (80 pts)
- **Bônus Quântico:** Recuperação automática (+200 pts)

## 🧪 Como testar

### Teste básico:
```bash
# Executar sistema original (fragmentado)
python quantum_data_sync.py

# Executar sua solução
python quantum_sync_fixed.py
```

### Teste de consistência:
```bash
# Simular falha de MongoDB
docker-compose stop mongodb

# Tentar atualização (deve fazer rollback)
python test_consistency.py

# Verificar estado dos dados
python verify_consistency.py
```

### Teste de conflitos:
```bash
# Simular escritas concorrentes
python test_concurrent_writes.py

# Verificar resolução de conflitos
python verify_conflict_resolution.py
```

## 🌌 Dimensões dos Dados

### PostgreSQL (Relacional):
- **Schema:** users(id, name, email, created_at, updated_at)
- **Tipo:** Dados estruturados e transacionais
- **ACID:** Full compliance

### MongoDB (Document):
- **Collection:** user_preferences
- **Tipo:** Dados flexíveis e configurações
- **Consistência:** Eventual

### Neo4j (Graph):
- **Nodes:** User, Relationships: FOLLOWS
- **Tipo:** Rede social e relacionamentos
- **Consistência:** Strong

## 💀 CAOS QUÂNTICO

Este é o desafio mais complexo em termos de consistência de dados. Resolver o problema requer conhecimento profundo de:
- Transações distribuídas (2PC/3PC)
- Teorema CAP
- Resolução de conflitos
- Recuperação de partições
- Coordenação de sistemas heterogêneos
