const express = require('express');
const { AIOrchestrator } = require('./ai-orchestrator-broken');

const app = express();
app.use(express.json());

const orchestrator = new AIOrchestrator();

// Endpoint para processar requests de IA
app.post('/api/ai/process', async (req, res) => {
    try {
        const { prompt, options = {} } = req.body;
        
        if (!prompt) {
            return res.status(400).json({ error: 'Prompt é obrigatório' });
        }
        
        console.log(`[${new Date().toISOString()}] Nova requisição de IA`);
        
        const result = await orchestrator.processRequest(prompt, options);
        
        res.json({
            success: true,
            result: result,
            timestamp: new Date().toISOString()
        });
        
    } catch (error) {
        console.error('Erro no endpoint:', error.message);
        res.status(500).json({
            success: false,
            error: error.message,
            timestamp: new Date().toISOString()
        });
    }
});

// Endpoint para estatísticas
app.get('/api/ai/stats', (req, res) => {
    const stats = orchestrator.getUsageStats();
    
    res.json({
        usage: stats,
        timestamp: new Date().toISOString()
    });
});

// Health check
app.get('/health', (req, res) => {
    res.json({
        status: 'ok',
        service: 'ai-orchestrator',
        timestamp: new Date().toISOString()
    });
});

// Teste de carga
app.post('/api/ai/load-test', async (req, res) => {
    const { requests = 10 } = req.body;
    
    console.log(`🔥 Iniciando teste de carga com ${requests} requisições`);
    
    const promises = [];
    for (let i = 0; i < requests; i++) {
        promises.push(
            orchestrator.processRequest(`Load test prompt ${i}`)
                .catch(error => ({ error: error.message, index: i }))
        );
    }
    
    const results = await Promise.allSettled(promises);
    const successful = results.filter(r => r.status === 'fulfilled' && !r.value.error).length;
    const failed = results.length - successful;
    
    res.json({
        total: requests,
        successful,
        failed,
        success_rate: (successful / requests * 100).toFixed(2) + '%',
        usage: orchestrator.getUsageStats()
    });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`🦑 AI Integration Kraken API rodando na porta ${PORT}`);
    console.log('📋 Endpoints disponíveis:');
    console.log('  POST /api/ai/process - Processar prompt');
    console.log('  GET  /api/ai/stats - Estatísticas de uso');
    console.log('  POST /api/ai/load-test - Teste de carga');
    console.log('  GET  /health - Health check');
});
