// TEMPLATE PARA CONVERSÃO JAVASCRIPT
// Complete as funções abaixo

function validarEmail(email) {
    // TODO: Implementar validação de email
    // Dica: use RegExp em JavaScript
}

function gerarSenhaForte(tamanho = 12) {
    // TODO: Implementar geração de senha
    // Dica: use Math.random() e Math.floor()
}

function calcularHashSimples(texto) {
    // TODO: Implementar hash simples
    // Dica: use charCodeAt() para obter código ASCII
}

// Testes básicos
console.log("=== TESTES JAVASCRIPT ===");
console.log("Validar email:", validarEmail("test@example.com"));  // deve ser true
console.log("Senha forte:", gerarSenhaForte(8));                  // senha de 8 chars
console.log("Hash simples:", calcularHashSimples("hello"));       // mesmo valor do Python
