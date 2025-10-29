const express = require('express');
const app = express();

app.use(express.json());

// Simulação de instabilidade - falha 30% das vezes
const shouldFail = () => Math.random() < 0.3;

// Mock database de usuários
const usuarios = [
    { id: 1, nome: "João Silva", email: "joao@exemplo.com", idade: 28 },
    { id: 2, nome: "Maria Santos", email: "maria@exemplo.com", idade: 32 },
    { id: 3, nome: "Pedro Costa", email: "pedro@exemplo.com", idade: 25 },
    { id: 4, nome: "Ana Lima", email: "ana@exemplo.com", idade: 29 },
    { id: 5, nome: "Carlos Mendes", email: "carlos@exemplo.com", idade: 35 }
];

app.get('/health', (req, res) => {
    res.json({ 
        status: 'ok', 
        service: 'user-service',
        timestamp: new Date().toISOString()
    });
});

app.get('/users/:id', async (req, res) => {
    console.log(`[USER-SERVICE] Buscando usuário ${req.params.id}`);
    
    // Simula instabilidade
    if (shouldFail()) {
        console.log('[USER-SERVICE] Simulando falha do serviço');
        return res.status(500).json({ 
            error: 'Serviço temporariamente indisponível',
            code: 'SERVICE_UNAVAILABLE'
        });
    }
    
    // Simula delay de rede/processamento
    await new Promise(resolve => setTimeout(resolve, Math.random() * 1000 + 500));
    
    const userId = parseInt(req.params.id);
    const user = usuarios.find(u => u.id === userId);
    
    if (!user) {
        return res.status(404).json({ error: 'Usuário não encontrado' });
    }
    
    console.log(`[USER-SERVICE] Usuário encontrado: ${user.nome}`);
    res.json(user);
});

app.get('/users', async (req, res) => {
    console.log('[USER-SERVICE] Listando todos os usuários');
    
    if (shouldFail()) {
        return res.status(500).json({ error: 'Falha na listagem de usuários' });
    }
    
    await new Promise(resolve => setTimeout(resolve, 300));
    res.json(usuarios);
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`👤 User Service rodando na porta ${PORT}`);
    console.log('⚠️  INSTÁVEL: Falha em 30% das requisições');
});
