// ai-orchestrator.js - SISTEMA EM CAOS TOTAL!
const axios = require('axios');

// API 1: OpenAI (Rate limit: 50/min)
// API 2: Claude (Rate limit: 100/min) 
// API 3: Gemini (Rate limit: 60/min)

class AIOrchestrator {
    constructor() {
        this.openaiKey = process.env.OPENAI_API_KEY || 'sk-fake-key';
        this.claudeKey = process.env.CLAUDE_API_KEY || 'claude-fake-key';
        this.geminiKey = process.env.GEMINI_API_KEY || 'gemini-fake-key';
        
        // Contadores de uso (sem persistência)
        this.usage = {
            openai: { requests: 0, lastReset: Date.now() },
            claude: { requests: 0, lastReset: Date.now() },
            gemini: { requests: 0, lastReset: Date.now() }
        };
    }
    
    async processRequest(prompt, options = {}) {
        // PROBLEMA 1: Sem load balancing
        // PROBLEMA 2: Sem fallback entre APIs
        // PROBLEMA 3: Sem rate limiting
        // PROBLEMA 4: Sem retry logic
        // PROBLEMA 5: Sem cache
        
        try {
            console.log(`Processando prompt: "${prompt.substring(0, 50)}..."`);
            
            // Sempre tenta OpenAI primeiro - GARGALO!
            const response = await this.callOpenAI(prompt, options);
            return response;
            
        } catch (error) {
            // PROBLEMA 6: Falha = fim do mundo
            console.error('Erro na IA:', error.message);
            throw new Error('IA não disponível');
        }
    }
    
    async callOpenAI(prompt, options) {
        // Simula chamada para OpenAI (sem rate limiting)
        console.log('🤖 Tentando OpenAI...');
        
        // Simula falhas aleatórias (rate limit, timeout, etc)
        if (Math.random() < 0.3) {
            throw new Error('OpenAI Rate limit exceeded');
        }
        
        if (Math.random() < 0.2) {
            throw new Error('OpenAI Timeout');
        }
        
        // Simula delay de rede
        await new Promise(resolve => setTimeout(resolve, Math.random() * 2000 + 1000));
        
        this.usage.openai.requests++;
        
        return {
            provider: 'openai',
            response: `OpenAI response for: ${prompt}`,
            tokens: Math.floor(Math.random() * 100) + 50,
            cost: 0.002 * (Math.floor(Math.random() * 100) + 50)
        };
    }
    
    async callClaude(prompt, options) {
        // Função não utilizada devido ao problema de load balancing
        console.log('🧠 Tentando Claude...');
        
        if (Math.random() < 0.15) {
            throw new Error('Claude Rate limit exceeded');
        }
        
        await new Promise(resolve => setTimeout(resolve, Math.random() * 1500 + 800));
        
        this.usage.claude.requests++;
        
        return {
            provider: 'claude',
            response: `Claude response for: ${prompt}`,
            tokens: Math.floor(Math.random() * 120) + 40,
            cost: 0.0015 * (Math.floor(Math.random() * 120) + 40)
        };
    }
    
    async callGemini(prompt, options) {
        // Função não utilizada devido ao problema de load balancing
        console.log('💎 Tentando Gemini...');
        
        if (Math.random() < 0.25) {
            throw new Error('Gemini Rate limit exceeded');
        }
        
        await new Promise(resolve => setTimeout(resolve, Math.random() * 1200 + 600));
        
        this.usage.gemini.requests++;
        
        return {
            provider: 'gemini',
            response: `Gemini response for: ${prompt}`,
            tokens: Math.floor(Math.random() * 80) + 60,
            cost: 0.001 * (Math.floor(Math.random() * 80) + 60)
        };
    }
    
    getUsageStats() {
        return this.usage;
    }
}

// Casos críticos de uso para teste:
async function testCriticalScenarios() {
    const orchestrator = new AIOrchestrator();
    
    console.log('🔥 TESTE 1: 500 requests simultâneos chegando');
    const promises = [];
    for (let i = 0; i < 10; i++) { // Reduzido para demo
        promises.push(orchestrator.processRequest(`Test prompt ${i}`));
    }
    
    try {
        const results = await Promise.allSettled(promises);
        console.log(`Sucessos: ${results.filter(r => r.status === 'fulfilled').length}`);
        console.log(`Falhas: ${results.filter(r => r.status === 'rejected').length}`);
    } catch (error) {
        console.error('Teste falhou:', error);
    }
    
    console.log('\n📊 Usage stats:', orchestrator.getUsageStats());
}

// Simular problemas
async function simulateProblems() {
    console.log('\n🚨 SIMULANDO PROBLEMAS:');
    console.log('1. 500 requests simultâneos chegando');
    console.log('2. OpenAI fora do ar por 5 minutos');
    console.log('3. Rate limits atingidos constantemente');
    console.log('4. Custos explodindo sem controle\n');
    
    await testCriticalScenarios();
}

module.exports = { AIOrchestrator, simulateProblems };

// Executar se chamado diretamente
if (require.main === module) {
    simulateProblems();
}
