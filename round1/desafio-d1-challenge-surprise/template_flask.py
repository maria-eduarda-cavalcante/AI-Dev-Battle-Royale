from flask import Flask, request, jsonify
import uuid
from datetime import datetime
import re

app = Flask(__name__)

# Armazenamento temporário em memória
dados_salvos = []

def validar_email(email):
    """Valida formato de email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validar_dados(dados):
    """Valida payload da requisição"""
    erros = []
    
    # TODO: Implementar validações
    # - nome: string obrigatório
    # - email: email válido obrigatório
    # - idade: número entre 18-100
    # - interesses: array de strings
    
    return erros

@app.route('/api/dados', methods=['POST'])
def criar_dados():
    try:
        # TODO: Implementar endpoint
        # 1. Obter dados do request JSON
        # 2. Validar dados
        # 3. Se inválido, retornar erro
        # 4. Se válido, gerar ID e timestamp
        # 5. Salvar em dados_salvos
        # 6. Retornar resposta de sucesso
        
        return jsonify({
            "status": "sucesso",
            "id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "erro", 
            "mensagem": str(e)
        }), 400

@app.route('/api/dados', methods=['GET'])
def listar_dados():
    """Endpoint extra para visualizar dados salvos"""
    return jsonify(dados_salvos)

if __name__ == '__main__':
    print("🚀 API rodando em http://localhost:5000")
    print("📋 Teste com: curl -X POST http://localhost:5000/api/dados -H 'Content-Type: application/json' -d '{\"nome\":\"João\",\"email\":\"joao@test.com\",\"idade\":25,\"interesses\":[\"tech\"]}'")
    app.run(debug=True, port=5000)
