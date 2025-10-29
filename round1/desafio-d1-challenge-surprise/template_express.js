const express = require('express');
const { v4: uuidv4 } = require('uuid');
const app = express();

// Middleware para parsing JSON
app.use(express.json());

// Armazenamento temporário em memória
let dadosSalvos = [];

function validarEmail(email) {
    // TODO: Implementar validação de email
    const pattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
    return pattern.test(email);
}

function validarDados(dados) {
    const erros = [];
    
    // TODO: Implementar validações
    // - nome: string obrigatório
    // - email: email válido obrigatório  
    // - idade: número entre 18-100
    // - interesses: array de strings
    
    return erros;
}

app.post('/api/dados', (req, res) => {
    try {
        // TODO: Implementar endpoint
        // 1. Obter dados do req.body
        // 2. Validar dados
        // 3. Se inválido, retornar erro 400
        // 4. Se válido, gerar ID e timestamp
        // 5. Salvar em dadosSalvos
        // 6. Retornar resposta de sucesso
        
        res.status(200).json({
            status: "sucesso",
            id: uuidv4(),
            timestamp: new Date().toISOString()
        });
        
    } catch (error) {
        res.status(400).json({
            status: "erro",
            mensagem: error.message
        });
    }
});

app.get('/api/dados', (req, res) => {
    // Endpoint extra para visualizar dados salvos
    res.json(dadosSalvos);
});

const PORT = 3000;
app.listen(PORT, () => {
    console.log(`🚀 API rodando em http://localhost:${PORT}`);
    console.log(`📋 Teste com: curl -X POST http://localhost:${PORT}/api/dados -H "Content-Type: application/json" -d '{"nome":"João","email":"joao@test.com","idade":25,"interesses":["tech"]}'`);
});
