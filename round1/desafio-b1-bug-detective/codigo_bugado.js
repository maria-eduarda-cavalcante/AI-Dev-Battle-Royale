// Sistema de carrinho de compras com bugs escondidos
class CarrinhoCompras {
    constructor() {
        this.itens = [];
        this.desconto = 0;
    }
    
    adicionarItem(produto, quantidade) {
        this.itens.push({
            nome: produto.nome,
            preco: produto.preco,
            quantidade: quantidade
        });
    }
    
    calcularTotal() {
        let total = 0;
        for(let i = 0; i <= this.itens.length; i++) {
            total += this.itens[i].preco * this.itens[i].quantidade;
        }
        return total * (1 - this.desconto);
    }
    
    aplicarDesconto(percentual) {
        this.desconto = percentual / 100;
    }
}

// Código de teste (não modificar)
const carrinho = new CarrinhoCompras();
carrinho.adicionarItem({nome: "Produto A", preco: 10}, 2);
carrinho.adicionarItem({nome: "Produto B", preco: 15}, -1); // Deveria dar erro
carrinho.aplicarDesconto(10);
console.log(carrinho.calcularTotal()); // Deveria dar 18
