const express = require('express');
const app = express();

app.use(express.json());

// Mock database de produtos
const produtos = [
    { id: 1, nome: "Smartphone Pro", preco: 899.99, categoria: "eletrônicos", estoque: 50 },
    { id: 2, nome: "Notebook Gamer", preco: 1299.99, categoria: "eletrônicos", estoque: 25 },
    { id: 3, nome: "Fone Bluetooth", preco: 199.99, categoria: "acessórios", estoque: 100 },
    { id: 4, nome: "Smart Watch", preco: 299.99, categoria: "wearables", estoque: 75 },
    { id: 5, nome: "Tablet 10\"", preco: 449.99, categoria: "eletrônicos", estoque: 30 }
];

app.get('/health', (req, res) => {
    res.json({ 
        status: 'ok', 
        service: 'product-service',
        timestamp: new Date().toISOString()
    });
});

app.get('/products/:id', async (req, res) => {
    console.log(`[PRODUCT-SERVICE] Buscando produto ${req.params.id}`);
    
    // PROBLEMA: Timeout muito longo (20 segundos)
    const delay = Math.random() * 20000 + 5000; // 5-25 segundos
    console.log(`[PRODUCT-SERVICE] Simulando delay de ${Math.round(delay)}ms`);
    
    await new Promise(resolve => setTimeout(resolve, delay));
    
    const productId = parseInt(req.params.id);
    const product = produtos.find(p => p.id === productId);
    
    if (!product) {
        return res.status(404).json({ error: 'Produto não encontrado' });
    }
    
    console.log(`[PRODUCT-SERVICE] Produto encontrado: ${product.nome}`);
    res.json(product);
});

app.get('/products', async (req, res) => {
    console.log('[PRODUCT-SERVICE] Listando todos os produtos');
    
    // Delay menor para listagem
    await new Promise(resolve => setTimeout(resolve, 2000));
    res.json(produtos);
});

app.put('/products/:id/stock', async (req, res) => {
    const productId = parseInt(req.params.id);
    const { quantidade } = req.body;
    
    const product = produtos.find(p => p.id === productId);
    if (!product) {
        return res.status(404).json({ error: 'Produto não encontrado' });
    }
    
    if (product.estoque < quantidade) {
        return res.status(400).json({ error: 'Estoque insuficiente' });
    }
    
    product.estoque -= quantidade;
    res.json({ message: 'Estoque atualizado', produto: product });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`📦 Product Service rodando na porta ${PORT}`);
    console.log('🐌 LENTO: Delays de 5-25 segundos por requisição');
});
