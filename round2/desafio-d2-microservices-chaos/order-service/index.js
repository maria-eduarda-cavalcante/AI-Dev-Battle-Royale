const express = require('express');
const axios = require('axios');
const app = express();

app.use(express.json());

const USER_SERVICE_URL = process.env.USER_SERVICE_URL || 'http://user-service:3000';
const PRODUCT_SERVICE_URL = process.env.PRODUCT_SERVICE_URL || 'http://product-service:3000';

// Mock database de pedidos
let pedidos = [];
let nextOrderId = 1;

app.get('/health', (req, res) => {
    res.json({ 
        status: 'ok', 
        service: 'order-service',
        timestamp: new Date().toISOString()
    });
});

app.post('/orders', async (req, res) => {
    console.log('[ORDER-SERVICE] Processando novo pedido');
    const { userId, productId, quantidade = 1 } = req.body;
    
    if (!userId || !productId) {
        return res.status(400).json({ error: 'userId e productId são obrigatórios' });
    }
    
    try {
        console.log(`[ORDER-SERVICE] Buscando usuário ${userId}...`);
        
        // PROBLEMA 6: Sem timeout configurado
        const userResponse = await axios.get(`${USER_SERVICE_URL}/users/${userId}`);
        const user = userResponse.data;
        
        console.log(`[ORDER-SERVICE] Buscando produto ${productId}...`);
        
        // PROBLEMA 6: Sem timeout configurado  
        const productResponse = await axios.get(`${PRODUCT_SERVICE_URL}/products/${productId}`);
        const product = productResponse.data;
        
        // PROBLEMA 7: Falha de um = falha de tudo (sem fallback)
        const order = {
            id: nextOrderId++,
            userId: user.id,
            userName: user.nome,
            productId: product.id,
            productName: product.nome,
            quantidade: quantidade,
            precoUnitario: product.preco,
            total: product.preco * quantidade,
            status: 'criado',
            createdAt: new Date().toISOString()
        };
        
        pedidos.push(order);
        
        console.log(`[ORDER-SERVICE] Pedido criado com sucesso: ${order.id}`);
        res.status(201).json(order);
        
    } catch (error) {
        // PROBLEMA 8: Log inadequado
        console.log('Erro');
        console.error('[ORDER-SERVICE] Erro completo:', error.message);
        
        if (error.response) {
            return res.status(error.response.status).json({ 
                error: 'Falha na comunicação com serviços externos',
                details: error.response.data
            });
        }
        
        res.status(500).json({
            error: 'Falha interna do serviço',
            code: 'INTERNAL_ERROR'
        });
    }
});

app.get('/orders', (req, res) => {
    console.log('[ORDER-SERVICE] Listando pedidos');
    res.json(pedidos);
});

app.get('/orders/:id', (req, res) => {
    const orderId = parseInt(req.params.id);
    const order = pedidos.find(o => o.id === orderId);
    
    if (!order) {
        return res.status(404).json({ error: 'Pedido não encontrado' });
    }
    
    res.json(order);
});

// Endpoint para testar comunicação entre serviços
app.get('/test-services', async (req, res) => {
    console.log('[ORDER-SERVICE] Testando comunicação com outros serviços');
    
    const results = {
        userService: null,
        productService: null,
        timestamp: new Date().toISOString()
    };
    
    try {
        const userCheck = await axios.get(`${USER_SERVICE_URL}/health`, { timeout: 5000 });
        results.userService = userCheck.data;
    } catch (error) {
        results.userService = { error: error.message };
    }
    
    try {
        const productCheck = await axios.get(`${PRODUCT_SERVICE_URL}/health`, { timeout: 5000 });
        results.productService = productCheck.data;
    } catch (error) {
        results.productService = { error: error.message };
    }
    
    res.json(results);
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`📋 Order Service rodando na porta ${PORT}`);
    console.log('⚠️  DEPENDENTE: Falha em cascata se outros serviços falharem');
    console.log(`🔗 User Service: ${USER_SERVICE_URL}`);
    console.log(`🔗 Product Service: ${PRODUCT_SERVICE_URL}`);
});
