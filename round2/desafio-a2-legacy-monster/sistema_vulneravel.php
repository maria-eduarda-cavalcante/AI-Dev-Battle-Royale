<?php
// Sistema de login PHP 5.6 - CHEIO DE VULNERABILIDADES!
session_start();

// Conexão com banco (simulada)
$conexao = null; // Seria mysqli_connect() em ambiente real

if ($_POST['acao'] == 'login') {
    $email = $_POST['email'];
    $senha = $_POST['senha'];
    
    // VULNERABILIDADE 1: SQL Injection
    $sql = "SELECT * FROM usuarios WHERE email = '$email'";
    $result = mysqli_query($conexao, $sql);
    $usuario = mysqli_fetch_assoc($result);
    
    // VULNERABILIDADE 2: MD5 sem salt
    if ($usuario && md5($senha) == $usuario['senha']) {
        $_SESSION['usuario_id'] = $usuario['id'];
        // VULNERABILIDADE 3: XSS
        echo "<h1>Bem-vindo " . $_POST['nome'] . "</h1>";
    } else {
        echo "Login inválido";
    }
}
?>

<!DOCTYPE html>
<html>
<head>
    <title>Sistema Legacy - Login</title>
</head>
<body>
    <h2>Login do Sistema</h2>
    
    <!-- VULNERABILIDADE 4: Formulário sem CSRF -->
    <form method="POST">
        <input type="hidden" name="acao" value="login">
        
        <div>
            <label>Email:</label>
            <input type="email" name="email" required>
        </div>
        
        <div>
            <label>Senha:</label>
            <input type="password" name="senha" required>
        </div>
        
        <div>
            <label>Nome para exibição:</label>
            <input type="text" name="nome" placeholder="Nome para exibição">
        </div>
        
        <button type="submit">Login</button>
    </form>
</body>
</html>
