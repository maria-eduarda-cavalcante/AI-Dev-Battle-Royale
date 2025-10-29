// TEMPLATE PARA CONVERSÃO JAVA
import java.util.Random;
import java.util.regex.Pattern;

public class Template {
    
    // TODO: Implementar validação de email
    public static boolean validarEmail(String email) {
        // Dica: use Pattern.matches()
        return false;
    }
    
    // TODO: Implementar geração de senha
    public static String gerarSenhaForte(int tamanho) {
        // Dica: use Random e StringBuilder
        return "";
    }
    
    // TODO: Implementar hash simples
    public static int calcularHashSimples(String texto) {
        // Dica: use charAt() e casting para int
        return 0;
    }
    
    public static void main(String[] args) {
        System.out.println("=== TESTES JAVA ===");
        System.out.println("Validar email: " + validarEmail("test@example.com"));  // deve ser true
        System.out.println("Senha forte: " + gerarSenhaForte(8));                  // senha de 8 chars
        System.out.println("Hash simples: " + calcularHashSimples("hello"));       // mesmo valor do Python
    }
}
