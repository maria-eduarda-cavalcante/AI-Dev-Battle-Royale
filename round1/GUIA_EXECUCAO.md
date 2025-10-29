# 🚀 GUIA DE EXECUÇÃO - ROUND 1

Este guia contém instruções rápidas para executar todos os desafios do Round 1.

## 📋 Pré-requisitos

### Para todos os desafios:
- Python 3.8+
- Node.js 16+
- Java 11+ (opcional, apenas para Desafio A1)

### Instalação rápida:
```bash
# Python (se não tiver)
brew install python

# Node.js (se não tiver)  
brew install node

# Java (se não tiver)
brew install openjdk
```

## 🔄 DESAFIO A1: CODE TRANSLATOR

### Execução:
```bash
cd desafio-a1-translator

# Teste o código Python original
python codigo_original.py

# Para JavaScript (após implementar)
node solucao.js

# Para Java (após implementar)
javac Solucao.java && java Solucao
```

### Arquivos para criar:
- `solucao.js` OU `Solucao.java`
- Arquivo de teste demonstrando equivalência

---

## 🐛 DESAFIO B1: BUG DETECTIVE

### Execução:
```bash
cd desafio-b1-bug-detective

# Execute o código com bugs (vai dar erro)
node codigo_bugado.js

# Execute sua solução (após corrigir)
node solucao_corrigida.js
```

### Arquivos para criar:
- `solucao_corrigida.js`
- `relatorio_bugs.md`

---

## 📝 DESAFIO C1: INSTANT DOCS

### Execução:
```bash
cd desafio-c1-instant-docs

# Analise o código sem documentação
python codigo_sem_docs.py

# Teste sua documentação (após implementar)
python solucao_documentada.py
```

### Arquivos para criar:
- `solucao_documentada.py`
- `exemplos_uso.py`

---

## 🎲 DESAFIO D1: CHALLENGE SURPRISE

### Opção 1: Python/Flask
```bash
cd desafio-d1-challenge-surprise

# Instalar dependências
pip install -r requirements.txt

# Executar (após implementar)
python app.py

# Testar em outro terminal
./test_api.sh
```

### Opção 2: Node.js/Express
```bash
cd desafio-d1-challenge-surprise

# Instalar dependências
npm install

# Executar (após implementar)
npm start

# Testar em outro terminal
./test_api.sh
```

### Arquivos para criar:
- `app.py` OU `server.js` (implementação completa)
- Opcional: testes automatizados

---

## 📊 CHECKLIST FINAL

### Antes de submeter:
- [ ] Código executa sem erros
- [ ] Testes passam conforme esperado
- [ ] Documentação/comentários incluídos
- [ ] Arquivos organizados corretamente

### Estrutura esperada por desafio:
```
desafio-XX/
├── README.md (instruções)
├── arquivo_original (código base)
├── sua_solucao (código implementado)
└── arquivos_extras (testes, docs, etc.)
```

## 🆘 SOLUÇÃO DE PROBLEMAS

### Erro de permissão no script:
```bash
chmod +x test_api.sh
```

### Python não encontrado:
```bash
which python3
# Use python3 ao invés de python se necessário
```

### Node.js módulos não encontrados:
```bash
npm install
```

### Java não compila:
```bash
# Verificar versão
java -version
javac -version
```

## 🏆 DICAS DE PONTUAÇÃO

- **Funcionalidade:** Código deve executar sem erros
- **Qualidade:** Código limpo e bem estruturado  
- **Testes:** Demonstração prática funcionando
- **Bônus:** Otimizações e explicações extras

Boa sorte! 🚀
