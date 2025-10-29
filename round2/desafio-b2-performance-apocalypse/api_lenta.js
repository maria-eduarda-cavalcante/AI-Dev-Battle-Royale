const express = require('express');
const app = express();

app.use(express.json());

// API com performance TERRÍVEL - 50+ segundos de resposta
app.get('/usuarios/:id/recomendacoes', async (req, res) => {
    console.time('recomendacoes');
    const userId = parseInt(req.params.id);
    
    console.log(`Processando recomendações para usuário ${userId}...`);
    
    // PROBLEMA 1: Algoritmo O(n³) desnecessário
    const usuarios = await getUsuarios(); // 100 usuários
    const produtos = await getProdutos(); // 100 produtos
    const avaliacoes = await getAvaliacoes(); // 1000+ avaliações
    
    let recomendacoes = [];
    
    // Triple nested loop - ALGORITMO ASSASSINO!
    for(let i = 0; i < usuarios.length; i++) {
        for(let j = 0; j < produtos.length; j++) {
            for(let k = 0; k < avaliacoes.length; k++) {
                // Query para cada iteração - N+1 PROBLEM!
                const similaridade = await calcularSimilaridade(
                    userId, usuarios[i].id, produtos[j].id
                );
                
                if(similaridade > 0.8) {
                    recomendacoes.push({
                        produto: produtos[j],
                        score: similaridade,
                        usuario_similar: usuarios[i]
                    });
                }
            }
        }
    }
    
    console.timeEnd('recomendacoes');
    console.log(`Total de recomendações encontradas: ${recomendacoes.length}`);
    
    res.json({
        usuario_id: userId,
        total_recomendacoes: recomendacoes.length,
        recomendacoes: recomendacoes.slice(0, 10) // Apenas primeiras 10
    });
});

async function calcularSimilaridade(user1, user2, produtoId) {
    // Simula cálculo pesado sem cache
    await new Promise(resolve => setTimeout(resolve, 100));
    return Math.random();
}

// Mock functions para teste
async function getUsuarios() {
    console.log('Buscando usuários...');
    await new Promise(resolve => setTimeout(resolve, 200)); // Simula delay de DB
    return Array.from({length: 100}, (_, i) => ({
        id: i+1, 
        nome: `User${i+1}`,
        idade: 20 + (i % 50),
        interesses: [`categoria${i%5}`, `categoria${(i+1)%5}`]
    }));
}

async function getProdutos() {
    console.log('Buscando produtos...');
    await new Promise(resolve => setTimeout(resolve, 300)); // Simula delay de DB
    return Array.from({length: 100}, (_, i) => ({
        id: i+1, 
        nome: `Produto${i+1}`,
        categoria: `categoria${i%5}`,
        preco: 10 + (i % 100)
    }));
}

async function getAvaliacoes() {
    console.log('Buscando avaliações...');
    await new Promise(resolve => setTimeout(resolve, 500)); // Simula delay de DB
    return Array.from({length: 1000}, (_, i) => ({
        id: i+1,
        userId: (i % 100) + 1,
        produtoId: (i % 100) + 1,
        nota: Math.floor(Math.random() * 5) + 1,
        comentario: `Comentário ${i+1}`
    }));
}

// Endpoint para testar
app.get('/test', (req, res) => {
    res.json({
        message: 'API funcionando!',
        timestamp: new Date().toISOString(),
        endpoints: [
            'GET /usuarios/:id/recomendacoes - Algoritmo lento'
        ]
    });
});

const PORT = 3000;
app.listen(PORT, () => {
    console.log(`🐌 API LENTA rodando em http://localhost:${PORT}`);
    console.log('📊 Teste com: GET /usuarios/1/recomendacoes');
    console.log('⚠️  AVISO: Este endpoint demora 50+ segundos!');
});
