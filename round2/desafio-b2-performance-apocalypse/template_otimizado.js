const express = require('express');
const app = express();

app.use(express.json());

// TODO: Implementar cache
const cache = new Map();

// TODO: Implementar API otimizada
app.get('/usuarios/:id/recomendacoes', async (req, res) => {
    console.time('recomendacoes_otimizadas');
    const userId = parseInt(req.params.id);
    
    // TODO: Verificar cache primeiro
    const cacheKey = `recomendacoes_${userId}`;
    if (cache.has(cacheKey)) {
        console.log('Cache hit!');
        console.timeEnd('recomendacoes_otimizadas');
        return res.json(cache.get(cacheKey));
    }
    
    try {
        // TODO: Otimizar busca de dados (paralelas ao invés de sequenciais)
        const [usuarios, produtos, avaliacoes] = await Promise.all([
            getUsuarios(),
            getProdutos(), 
            getAvaliacoes()
        ]);
        
        // TODO: Implementar algoritmo otimizado O(n) ao invés de O(n³)
        const recomendacoes = calcularRecomendacoesOtimizadas(userId, usuarios, produtos, avaliacoes);
        
        const resultado = {
            usuario_id: userId,
            total_recomendacoes: recomendacoes.length,
            recomendacoes: recomendacoes.slice(0, 10),
            cached_at: new Date().toISOString()
        };
        
        // TODO: Salvar no cache por 5 minutos
        cache.set(cacheKey, resultado);
        setTimeout(() => cache.delete(cacheKey), 5 * 60 * 1000);
        
        console.timeEnd('recomendacoes_otimizadas');
        res.json(resultado);
        
    } catch (error) {
        console.error('Erro:', error);
        res.status(500).json({ error: 'Erro interno do servidor' });
    }
});

function calcularRecomendacoesOtimizadas(userId, usuarios, produtos, avaliacoes) {
    // TODO: Implementar algoritmo otimizado
    // Dicas:
    // 1. Criar mapas/índices para busca rápida
    // 2. Filtrar dados relevantes primeiro
    // 3. Evitar loops aninhados desnecessários
    // 4. Usar algoritmos mais eficientes
    
    const recomendacoes = [];
    
    // Exemplo de otimização: criar índices
    const avaliacoesPorUsuario = new Map();
    avaliacoes.forEach(av => {
        if (!avaliacoesPorUsuario.has(av.userId)) {
            avaliacoesPorUsuario.set(av.userId, []);
        }
        avaliacoesPorUsuario.get(av.userId).push(av);
    });
    
    // TODO: Implementar lógica de recomendação eficiente
    
    return recomendacoes;
}

// Funções otimizadas (versões mais rápidas)
async function getUsuarios() {
    // TODO: Simular cache de banco ou busca otimizada
    await new Promise(resolve => setTimeout(resolve, 50)); // Reduzido de 200ms
    return Array.from({length: 100}, (_, i) => ({
        id: i+1, 
        nome: `User${i+1}`,
        idade: 20 + (i % 50),
        interesses: [`categoria${i%5}`, `categoria${(i+1)%5}`]
    }));
}

async function getProdutos() {
    // TODO: Simular cache de banco ou busca otimizada
    await new Promise(resolve => setTimeout(resolve, 50)); // Reduzido de 300ms
    return Array.from({length: 100}, (_, i) => ({
        id: i+1, 
        nome: `Produto${i+1}`,
        categoria: `categoria${i%5}`,
        preco: 10 + (i % 100)
    }));
}

async function getAvaliacoes() {
    // TODO: Simular cache de banco ou busca otimizada
    await new Promise(resolve => setTimeout(resolve, 100)); // Reduzido de 500ms
    return Array.from({length: 1000}, (_, i) => ({
        id: i+1,
        userId: (i % 100) + 1,
        produtoId: (i % 100) + 1,
        nota: Math.floor(Math.random() * 5) + 1
    }));
}

// Endpoint para limpar cache
app.delete('/cache', (req, res) => {
    cache.clear();
    res.json({ message: 'Cache limpo com sucesso' });
});

// Endpoint para estatísticas
app.get('/stats', (req, res) => {
    res.json({
        cache_size: cache.size,
        cache_keys: Array.from(cache.keys()),
        uptime: process.uptime()
    });
});

const PORT = 3001;
app.listen(PORT, () => {
    console.log(`🚀 API OTIMIZADA rodando em http://localhost:${PORT}`);
    console.log('📊 Teste com: GET /usuarios/1/recomendacoes');
    console.log('🎯 Meta: < 5 segundos de resposta');
});
