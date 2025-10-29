# ⏰ DESAFIO D3: TIME TITAN CHALLENGE

## 🎭 CENÁRIO ÉPICO
> *"O Titã do Tempo distorceu o continuum espaço-temporal! Sistemas distribuídos em diferentes fusos horários estão dessincronizados. Eventos chegando fora de ordem, timestamps corrompidos, race conditions épicas. Apenas um mestre do tempo pode restaurar a ordem cronológica antes que a causalidade entre em colapso!"*

## 📋 Instruções
Implementar sistema de sincronização temporal distribuída resistente a falhas.

## 🚀 Como executar

### Sistema caótico:
```bash
# Executar sistema temporal fragmentado
python time_chaos_system.py

# Ver os problemas em ação:
# - Eventos fora de ordem
# - Clock skew entre servidores  
# - Race conditions
# - Partições de rede
```

### Sua solução:
```bash
python time_sync_fixed.py
```

## ⏰ Problemas Temporais

### Core Issues:
1. **Clock Skew** - Servidores com clocks dessincronizados
2. **Ordenação causal** - Eventos chegam fora de ordem
3. **Race conditions** - Operações concorrentes conflitantes
4. **Partições de rede** - Servidores ficam isolados
5. **Timestamp conflicts** - Diferentes fusos e delays
6. **Causalidade quebrada** - Efeito antes da causa

### Cenários Críticos:

#### 1. PROBLEMA DA CAUSALIDADE
```
Evento A: Usuário faz compra (12:00:01)
Evento B: Email enviado (12:00:00) ← Chegou antes!
```

#### 2. PROBLEMA DO CLOCK SKEW  
```
US-East:  12:00:00 UTC
Europe:   11:59:58 UTC (-2s)
Asia:     12:00:05 UTC (+5s)
```

#### 3. PROBLEMA DA REDE PARTICIONADA
```
[US-East] ←→ [Europe] ✗ [Asia]
Europa fica offline por 2 segundos
```

#### 4. PROBLEMA DO RACE CONDITION
```
User1: Edita doc em US-East  (12:00:01)
User2: Edita doc em Asia     (12:00:01 + 5s skew)
Qual versão vence?
```

## 📁 Arquivos
- `time_chaos_system.py` - Sistema temporal caótico

### Arquivos para criar:
- `time_sync_fixed.py` - Sistema com logical clocks
- `lamport_clock.py` - Implementação Lamport timestamps
- `vector_clock.py` - Vector clocks para causalidade  
- `causal_ordering.py` - Algoritmo de ordenação causal
- `partition_recovery.py` - Recuperação de partições

## ✅ Checklist
- [ ] Logical clocks implementados (Lamport)
- [ ] Detecção de eventos fora de ordem
- [ ] Algoritmo de ordenação causal
- [ ] Resiliência a partições de rede
- [ ] Resolução de conflitos temporais
- [ ] **Bônus:** Vector clocks + recuperação total

## 🏆 Pontuação
- Logical clocks implementados (100 pts)
- Ordenação causal funcional (100 pts)
- Detecção de disorders (80 pts)
- Resiliência a falhas (80 pts)
- **Bônus Titan:** Recuperação total de timeline (+160 pts)

## 🧪 Como testar

### Teste básico:
```bash
# Executar sistema original (caótico)
python time_chaos_system.py

# Executar sua solução
python time_sync_fixed.py
```

### Testes específicos:
```bash
# Teste de causalidade
python test_causality.py

# Teste de clock skew
python test_clock_skew.py

# Teste de partições
python test_network_partition.py

# Teste de race conditions
python test_race_conditions.py
```

## 🕰️ Conceitos Avançados

### Lamport Timestamps:
- Logical clock que mantém ordem causal
- Increment on local event
- Update on message receive: max(local, received) + 1

### Vector Clocks:
- Array de logical clocks (um por processo)
- Detecta concorrência vs causalidade
- Mais preciso que Lamport

### Causal Ordering:
- Garantir que causa sempre precede efeito
- Buffering de mensagens até dependências chegarem
- Delivery order vs arrival order

### Partition Recovery:
- Detectar quando rede reconecta
- Sincronizar eventos perdidos
- Resolver conflitos de state

## 🌌 Algoritmos Necessários

### Para resolver o Titã do Tempo:

1. **Lamport Clock Algorithm**
   ```python
   def process_event(event):
       logical_clock += 1
       event.timestamp = logical_clock
   
   def receive_message(message):
       logical_clock = max(logical_clock, message.timestamp) + 1
   ```

2. **Causal Ordering**
   ```python
   def can_deliver(message):
       return all_dependencies_satisfied(message.dependencies)
   
   def buffer_until_deliverable(message):
       pending_queue.append(message)
   ```

3. **Partition Recovery**
   ```python
   def on_partition_heal():
       sync_missing_events()
       resolve_conflicts()
       rebuild_timeline()
   ```

## 💀 COMPLEXIDADE TEMPORAL

Este é o desafio mais avançado em sistemas distribuídos. Requer domínio de:
- Logical clocks (Lamport/Vector)
- Causal consistency
- Happened-before relationships
- Distributed consensus
- Network partition handling
- Conflict-free replicated data types (CRDTs)
