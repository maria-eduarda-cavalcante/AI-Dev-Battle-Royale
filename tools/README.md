# 🛠️ AI Development Challenges - Tools

Conjunto de ferramentas para administração e monitoramento do workshop AI Development Challenges.

## 📋 Ferramentas Disponíveis

### 🔍 Environment Checker
**Arquivo:** `environment-checker.py`

Verifica se todas as dependências necessárias estão instaladas e o ambiente está configurado corretamente.

```bash
# Verificação completa do ambiente
python3 tools/environment-checker.py

# Exemplo de output:
✅ Node.js encontrado: v18.17.0
✅ Docker está rodando
⚠️  Pacotes Python faltando: pymongo, neo4j
❌ Docker não está rodando
```

**Funcionalidades:**
- Verifica instalação de Node.js, Python, Docker
- Testa se Docker está rodando
- Verifica dependências npm e pip
- Checka disponibilidade de portas
- Relatório detalhado com status

---

### 📊 Score Calculator
**Arquivo:** `score-calculator.py`

Calcula pontuação dos desafios baseado nos critérios de avaliação oficiais.

```bash
# Uso programático
from tools.score_calculator import ScoreCalculator

calculator = ScoreCalculator()
score = calculator.calculate_challenge_score(
    "round1", "desafio-a1", 
    {"functionality": 95, "code_quality": 90, "documentation": 85, "creativity": 80},
    time_taken=8
)
```

**Funcionalidades:**
- Cálculo preciso baseado em critérios oficiais
- Bônus por velocidade e excelência
- Relatórios detalhados por equipe
- Geração de leaderboard
- Exportação de resultados

---

### 🏥 Docker Health Check
**Arquivo:** `docker-health-check.sh`

Monitora saúde dos containers e serviços Docker.

```bash
# Verificação básica
./tools/docker-health-check.sh

# Com limpeza de containers parados
./tools/docker-health-check.sh --cleanup
```

**Funcionalidades:**
- Status de containers rodando
- Verificação de saúde dos serviços
- Monitoramento de uso de recursos
- Análise de logs de erro
- Limpeza automática
- Verificação de portas

---

### 📈 Performance Monitor
**Arquivo:** `performance-monitor.py`

Monitora performance do sistema durante os desafios.

```bash
# Monitoramento contínuo por 60 minutos
python3 tools/performance-monitor.py --duration 60 --interval 10

# Verificação única
python3 tools/performance-monitor.py --once

# Exemplo de output:
🖥️  SISTEMA - 14:30:15
🔥 CPU: 45.2% (8 cores)
💾 RAM: 67.8% (8.1GB/12.0GB)
💿 Disco: 23.4% (120GB/512GB)
🐳 DOCKER: 5 containers rodando
```

**Funcionalidades:**
- Monitoramento de CPU, memória, disco
- Estatísticas de containers Docker
- Top processos por recurso
- Sistema de alertas configurável
- Relatórios detalhados com histórico
- Exportação de dados

---

### 🎲 Challenge Generator
**Arquivo:** `challenge-generator.py`

Gera novos desafios automaticamente baseado em templates e categorias.

```bash
# Gerar desafio simples
python3 tools/challenge-generator.py --round round1 --letter e --type bug_detective

# Gerar múltiplos desafios
python3 tools/challenge-generator.py --count 3 --difficulty intermediate

# Desafio específico
python3 tools/challenge-generator.py \
  --round round2 \
  --type code_translator \
  --language python \
  --theme cyber_attack \
  --difficulty advanced
```

**Funcionalidades:**
- 5 tipos de desafios (translator, bug detective, optimizer, security, api)
- 12 temas narrativos épicos
- 3 níveis de dificuldade por categoria
- Geração automática de código
- Templates personalizáveis
- Estrutura completa de arquivos

---

### 🏆 Leaderboard Manager
**Arquivo:** `leaderboard-manager.py`

Gerencia ranking e estatísticas das equipes em tempo real.

```bash
# Registrar equipe
python3 tools/leaderboard-manager.py register "Equipe Alpha" --members "João" "Maria" "Pedro"

# Registrar submissão
python3 tools/leaderboard-manager.py submit "Equipe Alpha" round1 desafio-a1 8 \
  --functionality 95 --quality 90 --documentation 85 --creativity 80

# Mostrar leaderboard
python3 tools/leaderboard-manager.py show --limit 10

# Detalhes de equipe
python3 tools/leaderboard-manager.py team "Equipe Alpha"

# Exportar resultados
python3 tools/leaderboard-manager.py export --filename resultados_finais.json
```

**Funcionalidades:**
- Banco de dados SQLite integrado
- Registro de equipes e membros
- Tracking de submissões
- Cálculo automático de pontuação
- Leaderboard em tempo real
- Estatísticas por round
- Histórico completo de eventos
- Exportação de relatórios

---

## 🚀 Uso Rápido

### Setup Inicial
```bash
# Tornar scripts executáveis
chmod +x tools/*.sh
chmod +x tools/*.py

# Instalar dependências Python
pip3 install psutil sqlite3

# Verificar ambiente
python3 tools/environment-checker.py
```

### Fluxo Típico de Workshop

1. **Preparação:**
   ```bash
   # Verificar ambiente
   python3 tools/environment-checker.py
   
   # Verificar Docker
   ./tools/docker-health-check.sh
   ```

2. **Durante o Workshop:**
   ```bash
   # Iniciar monitoramento
   python3 tools/performance-monitor.py --duration 120 &
   
   # Registrar equipes
   python3 tools/leaderboard-manager.py register "Equipe Alpha" --members "João" "Maria"
   ```

3. **Avaliação:**
   ```bash
   # Registrar submissões
   python3 tools/leaderboard-manager.py submit "Equipe Alpha" round1 desafio-a1 8 \
     --functionality 95 --quality 90 --documentation 85 --creativity 80
   
   # Ver ranking
   python3 tools/leaderboard-manager.py show
   ```

4. **Pós-Workshop:**
   ```bash
   # Exportar resultados finais
   python3 tools/leaderboard-manager.py export --filename resultados_workshop.json
   ```

---

## 🔧 Personalização

### Configurações Disponíveis

**Score Calculator:**
- Critérios de avaliação por tipo de desafio
- Pesos dos critérios (funcionalidade, qualidade, etc.)
- Bônus por velocidade e excelência
- Pontuação base por dificuldade

**Performance Monitor:**
- Thresholds de alertas (CPU, memória, disco)
- Intervalo de coleta de dados
- Número de processos para monitorar
- Containers Docker para acompanhar

**Challenge Generator:**
- Templates de código por linguagem
- Narrativas por tema
- Critérios de avaliação específicos
- Estrutura de arquivos gerados

### Extensibilidade

Todas as ferramentas foram projetadas para serem facilmente extensíveis:

- **Novos tipos de desafios** no Challenge Generator
- **Critérios customizados** no Score Calculator
- **Métricas adicionais** no Performance Monitor
- **Integração com APIs** no Leaderboard Manager

---

## 📊 Integração

As ferramentas podem ser integradas em pipelines automatizados:

```bash
#!/bin/bash
# Pipeline completo de workshop

# 1. Verificação de ambiente
python3 tools/environment-checker.py || exit 1

# 2. Iniciar monitoramento
python3 tools/performance-monitor.py --duration 180 &
MONITOR_PID=$!

# 3. Workshop em execução...
# (equipes trabalhando nos desafios)

# 4. Finalizar e gerar relatórios
kill $MONITOR_PID
python3 tools/leaderboard-manager.py export
./tools/docker-health-check.sh --cleanup
```

---

## 📞 Suporte

Para problemas ou melhorias nas ferramentas:

1. **Issues no GitHub** para bugs
2. **Pull Requests** para contribuições
3. **Documentação** em cada arquivo Python
4. **Logs detalhados** em todos os scripts

---

**🛠️ Ferramentas desenvolvidas para tornar o AI Development Challenges mais eficiente e automatizado!**
