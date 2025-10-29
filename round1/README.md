# ⚡ ROUND 1 - QUICK FIXES

Desafios rápidos focados em velocidade e precisão. Tempo total: 20 minutos.

## 🚀 SETUP RÁPIDO

Para configurar todos os desafios automaticamente:

```bash
# Navegar para o Round 1
cd challenges/round1

# Executar setup automático
./setup.sh

# Ler guia detalhado
cat GUIA_EXECUCAO.md
```

### 📁 Estrutura dos Desafios
- `desafio-a1-translator/` - Code Translator (Python → JS/Java)
- `desafio-b1-bug-detective/` - Bug Detective (JavaScript)
- `desafio-c1-instant-docs/` - Instant Docs (Python)
- `desafio-d1-challenge-surprise/` - Challenge Surprise (API)

---

## 🔄 DESAFIO A1: CODE TRANSLATOR
**Tempo:** 10 minutos | **Pontos:** 150 total

### 🎯 MISSÃO
Converter código Python para JavaScript OU Java (escolha da equipe)

### 📦 CÓDIGO PYTHON FORNECIDO
```python
import re
import random

def validar_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def gerar_senha_forte(tamanho=12):
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

def calcular_hash_simples(texto):
    hash_value = 0
    for char in texto:
        hash_value = (hash_value * 31 + ord(char)) % 1000000
    return hash_value

# Testes básicos
print(validar_email("test@example.com"))  # True
print(gerar_senha_forte(8))              # Senha aleatória de 8 chars
print(calcular_hash_simples("hello"))    # Valor hash numérico
```

### ✅ ENTREGÁVEIS
- Código convertido funcionando na linguagem escolhida
- Teste simples demonstrando equivalência das 3 funções
- Comentários explicando principais diferenças

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Funcionalidade preservada (60 pts)
- Sintaxe correta (40 pts)
- Teste funcional (30 pts)
- **Bônus:** Otimizações específicas da linguagem (+20 pts)

---

## 🐛 DESAFIO B1: BUG DETECTIVE
**Tempo:** 10 minutos | **Pontos:** 150 total

### 🎯 MISSÃO
Encontrar e corrigir 2 bugs críticos no código JavaScript

### 📦 CÓDIGO BUGADO FORNECIDO
```javascript
// Sistema de carrinho de compras com bugs escondidos
class CarrinhoCompras {
    constructor() {
        this.itens = [];
        this.desconto = 0;
    }
    
    adicionarItem(produto, quantidade) {
        this.itens.push({
            nome: produto.nome,
            preco: produto.preco,
            quantidade: quantidade
        });
    }
    
    calcularTotal() {
        let total = 0;
        for(let i = 0; i <= this.itens.length; i++) {
            total += this.itens[i].preco * this.itens[i].quantidade;
        }
        return total * (1 - this.desconto);
    }
    
    aplicarDesconto(percentual) {
        this.desconto = percentual / 100;
    }
}

// Código de teste (não modificar)
const carrinho = new CarrinhoCompras();
carrinho.adicionarItem({nome: "Produto A", preco: 10}, 2);
carrinho.adicionarItem({nome: "Produto B", preco: 15}, -1); // Deveria dar erro
carrinho.aplicarDesconto(10);
console.log(carrinho.calcularTotal()); // Deveria dar 18
```

### ✅ ENTREGÁVEIS
- Lista dos 2 bugs com localização exata
- Explicação de cada problema
- Código corrigido funcionando
- Evidência dos testes passando

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Bug 1 identificado e corrigido (75 pts)
- Bug 2 identificado e corrigido (75 pts)
- **Bônus:** Explicação didática para júniores (+30 pts)

---

## 📝 DESAFIO C1: INSTANT DOCS
**Tempo:** 10 minutos | **Pontos:** 130 total

### 🎯 MISSÃO
Criar documentação completa para função complexa sem documentação

### 📦 CÓDIGO SEM DOCUMENTAÇÃO
```python
def processar_dados(dados, filtros=None, ordenar_por=None, limite=None):
    if not dados:
        return []
    
    resultado = dados[:]
    
    if filtros:
        for campo, valor in filtros.items():
            pass  # TODO: Implementar filtragem
    
    if ordenar_por:
        reverse = ordenar_por.startswith('-')
        campo = ordenar_por.lstrip('-')
        resultado.sort(key=lambda x: x.get(campo, ''), reverse=reverse)
    
    if limite and limite > 0:
        resultado = resultado[:limite]
    
    return resultado
```

### ✅ ENTREGÁVEIS
- Docstring completa da função
- Exemplos de uso com diferentes cenários
- Explicação de cada parâmetro
- Casos extremos documentados

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- Docstring técnica completa (50 pts)
- Exemplos práticos funcionais (40 pts)
- Casos extremos cobertos (25 pts)
- **Bônus:** Formatação profissional (+15 pts)

---

## 🎲 DESAFIO D1: CHALLENGE SURPRISE
**Tempo:** 10 minutos | **Pontos:** 140 total

### 🎯 MISSÃO
**[Revelado apenas quando o desafio começar]**

Criar uma API simples que:
1. Receba dados via POST
2. Valide formato obrigatório
3. Salve em estrutura temporária
4. Retorne confirmação JSON

### 📦 ESPECIFICAÇÃO TÉCNICA
**Endpoint:** `POST /api/dados`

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

### ✅ ENTREGÁVEIS
- API funcional (qualquer framework/linguagem)
- Validação completa dos dados
- Tratamento de erros
- Teste demonstrando funcionamento

### 🏆 CRITÉRIOS DE AVALIAÇÃO
- API funcional (60 pts)
- Validações implementadas (40 pts)
- Tratamento de erro (25 pts)
- **Bônus:** Testes automatizados (+15 pts)

---

## 🎯 VARIAÇÕES POR EQUIPE

### Equipes E1-J1
Cada equipe receberá uma variação específica dos desafios acima:

- **E1:** Code Translator (Python → C#)
- **F1:** Bug Detective (código React)
- **G1:** Instant Docs (função JavaScript)
- **H1:** Challenge Surprise (GraphQL endpoint)
- **I1:** Code Translator (Python → Go)
- **J1:** Bug Detective (código PHP)

### 📝 NOTAS IMPORTANTES
- Todos os desafios têm dificuldade equivalente
- Variações mantêm mesmo tempo e pontuação
- Material específico fornecido no início do round
- Equipes não podem trocar desafios entre si
